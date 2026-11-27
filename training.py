"""Train an Apple-and-Tomato leaf disease classifier on PlantVillage images.

The script uses PlantVillage's supplied colour train/test lists.  The test split is
never used to train or tune the model, so the reported test accuracy is meaningful
for this dataset.  It is still not a guarantee of performance on field photographs.
"""

from __future__ import annotations

import argparse
import csv
import json
import random
from collections import Counter, defaultdict
from pathlib import Path

import torch
import torch.nn as nn
from PIL import Image
from torch.optim import AdamW
from torch.optim.lr_scheduler import CosineAnnealingLR
from torch.utils.data import DataLoader, Dataset
from torchvision import transforms
from tqdm import tqdm

from web_app.utils.model_utils import build_model, get_inference_transform

PROJECT_ROOT = Path(__file__).resolve().parent
DEFAULT_DATA_DIR = PROJECT_ROOT / "Test"
IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
SEED = 42

# PlantVillage folder name -> label shown by the website.
CLASS_DIRECTORY_MAP = {
    "Apple___Apple_scab": "Apple_scab",
    "Apple___Black_rot": "Apple_Black_rot",
    "Apple___Cedar_apple_rust": "Apple_Cedar_apple_rust",
    "Apple___healthy": "Apple_healthy",
    "Tomato___Bacterial_spot": "Tomato_Bacterial_spot",
    "Tomato___Early_blight": "Tomato_Early_blight",
    "Tomato___Late_blight": "Tomato_Late_blight",
    "Tomato___Leaf_Mold": "Tomato_Leaf_Mold",
    "Tomato___Septoria_leaf_spot": "Tomato_Septoria_leaf_spot",
    "Tomato___Spider_mites Two-spotted_spider_mite": "Tomato_Spider_mites",
    "Tomato___Target_Spot": "Tomato_Target_Spot",
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": "Tomato_Yellow_Leaf_Curl_Virus",
    "Tomato___Tomato_mosaic_virus": "Tomato_mosaic_virus",
    "Tomato___healthy": "Tomato_healthy",
}
CLASS_NAMES = list(CLASS_DIRECTORY_MAP.values())
DIRECTORY_TO_LABEL = {directory: index for index, directory in enumerate(CLASS_DIRECTORY_MAP)}


class LeafDataset(Dataset):
    def __init__(self, samples: list[tuple[Path, int]], transform):
        self.samples = samples
        self.transform = transform

    def __len__(self) -> int:
        return len(self.samples)

    def __getitem__(self, index: int):
        path, label = self.samples[index]
        with Image.open(path) as image:
            image = image.convert("RGB")
        return self.transform(image), label


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Train an Apple and Tomato disease classifier.")
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR,
                        help="Test directory containing Apple/, Tomato/, and splits/.")
    parser.add_argument("--epochs", type=int, default=12)
    parser.add_argument("--batch-size", type=int, default=32)
    parser.add_argument("--learning-rate", type=float, default=3e-4)
    parser.add_argument("--num-workers", type=int, default=0,
                        help="Use 0 on macOS to avoid multiprocessing image-loader issues.")
    parser.add_argument("--min-test-accuracy", type=float, default=95.0,
                        help="Exit with a non-zero status if measured test accuracy is lower than this value.")
    parser.add_argument("--no-pretrained", action="store_true",
                        help="Do not download ImageNet EfficientNet-B0 weights. This usually lowers accuracy.")
    return parser.parse_args()


def choose_device() -> torch.device:
    if torch.cuda.is_available():
        return torch.device("cuda")
    if torch.backends.mps.is_available():
        return torch.device("mps")
    return torch.device("cpu")


def load_split_samples(data_dir: Path, split_name: str) -> list[tuple[Path, int]]:
    """Read the dataset's official split and retain only Apple and Tomato images."""
    split_file = data_dir / "splits" / f"color_{split_name}.txt"
    if not split_file.is_file():
        raise FileNotFoundError(
            f"Missing {split_file}. Run download_apple_tomato_dataset.sh before training."
        )

    samples: list[tuple[Path, int]] = []
    missing_files: list[Path] = []
    for line in split_file.read_text().splitlines():
        relative_path = Path(line.strip())
        source_directory = relative_path.parts[-2]
        if len(relative_path.parts) < 4 or source_directory not in DIRECTORY_TO_LABEL:
            continue
        plant_directory = "Apple" if source_directory.startswith("Apple___") else "Tomato"
        image_path = data_dir / plant_directory / source_directory / relative_path.name
        if image_path.suffix.lower() not in IMAGE_SUFFIXES:
            continue
        if not image_path.is_file():
            missing_files.append(image_path)
            continue
        samples.append((image_path, DIRECTORY_TO_LABEL[relative_path.parts[-2]]))

    if missing_files:
        raise FileNotFoundError(
            f"{len(missing_files)} files referenced by {split_file} are missing. "
            "Delete Test and download the dataset again."
        )
    if not samples:
        raise RuntimeError(f"No Apple or Tomato images were found through {split_file}.")
    return samples


def stratified_validation_split(samples: list[tuple[Path, int]], validation_fraction: float = 0.15):
    """Create a reproducible validation split from only the official training data."""
    grouped: dict[int, list[tuple[Path, int]]] = defaultdict(list)
    for sample in samples:
        grouped[sample[1]].append(sample)

    rng = random.Random(SEED)
    train_samples: list[tuple[Path, int]] = []
    validation_samples: list[tuple[Path, int]] = []
    for label, group in grouped.items():
        rng.shuffle(group)
        validation_count = max(1, round(len(group) * validation_fraction))
        validation_samples.extend(group[:validation_count])
        train_samples.extend(group[validation_count:])
    return train_samples, validation_samples


def count_by_label(samples: list[tuple[Path, int]]) -> dict[str, int]:
    counts = Counter(label for _, label in samples)
    return {CLASS_NAMES[label]: counts[label] for label in range(len(CLASS_NAMES))}


def run_epoch(model, loader, criterion, device, optimizer=None):
    is_training = optimizer is not None
    model.train(is_training)
    total_loss = 0.0
    correct = 0
    total = 0

    context = torch.enable_grad() if is_training else torch.no_grad()
    with context:
        for images, labels in tqdm(loader, leave=False, desc="train" if is_training else "validate"):
            images, labels = images.to(device), labels.to(device)
            if is_training:
                optimizer.zero_grad(set_to_none=True)
            logits = model(images)
            loss = criterion(logits, labels)
            if is_training:
                loss.backward()
                optimizer.step()
            total_loss += loss.item() * labels.size(0)
            correct += (logits.argmax(dim=1) == labels).sum().item()
            total += labels.size(0)

    return total_loss / total, 100.0 * correct / total


def evaluate(model, loader, device):
    model.eval()
    confusion = torch.zeros((len(CLASS_NAMES), len(CLASS_NAMES)), dtype=torch.int64)
    with torch.no_grad():
        for images, labels in tqdm(loader, leave=False, desc="test"):
            predictions = model(images.to(device)).argmax(dim=1).cpu()
            for actual, predicted in zip(labels, predictions):
                confusion[actual, predicted] += 1

    total = int(confusion.sum().item())
    correct = int(confusion.diag().sum().item())
    per_class = {}
    for index, class_name in enumerate(CLASS_NAMES):
        true_positive = int(confusion[index, index].item())
        false_positive = int(confusion[:, index].sum().item()) - true_positive
        false_negative = int(confusion[index, :].sum().item()) - true_positive
        precision = true_positive / (true_positive + false_positive) if true_positive + false_positive else 0.0
        recall = true_positive / (true_positive + false_negative) if true_positive + false_negative else 0.0
        f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
        per_class[class_name] = {"precision": precision, "recall": recall, "f1": f1,
                                 "support": int(confusion[index, :].sum().item())}

    metrics = {
        "test_accuracy": 100.0 * correct / total,
        "macro_precision": 100.0 * sum(item["precision"] for item in per_class.values()) / len(per_class),
        "macro_recall": 100.0 * sum(item["recall"] for item in per_class.values()) / len(per_class),
        "macro_f1": 100.0 * sum(item["f1"] for item in per_class.values()) / len(per_class),
        "test_samples": total,
        "per_class": per_class,
    }
    return metrics, confusion


def save_confusion_matrix(confusion: torch.Tensor, destination: Path) -> None:
    with destination.open("w", newline="") as output_file:
        writer = csv.writer(output_file)
        writer.writerow(["actual\\predicted", *CLASS_NAMES])
        for index, class_name in enumerate(CLASS_NAMES):
            writer.writerow([class_name, *confusion[index].tolist()])


def main() -> int:
    args = parse_args()
    if args.epochs < 1 or args.batch_size < 1:
        raise ValueError("--epochs and --batch-size must both be at least 1.")

    random.seed(SEED)
    torch.manual_seed(SEED)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(SEED)

    data_dir = args.data_dir.resolve()
    train_source = load_split_samples(data_dir, "train")
    official_test = load_split_samples(data_dir, "test")
    train_samples, validation_samples = stratified_validation_split(train_source)
    print(f"Training images: {len(train_samples)}")
    print(f"Validation images: {len(validation_samples)}")
    print(f"Official test images: {len(official_test)}")
    print("Training class counts:", json.dumps(count_by_label(train_samples), indent=2))

    training_transform = transforms.Compose([
        transforms.RandomResizedCrop(224, scale=(0.75, 1.0)),
        transforms.RandomHorizontalFlip(),
        transforms.RandomRotation(12),
        transforms.ColorJitter(brightness=0.15, contrast=0.15, saturation=0.10),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
    ])
    inference_transform = get_inference_transform()
    pin_memory = torch.cuda.is_available()
    loader_options = {"batch_size": args.batch_size, "num_workers": args.num_workers, "pin_memory": pin_memory}
    train_loader = DataLoader(LeafDataset(train_samples, training_transform), shuffle=True, **loader_options)
    validation_loader = DataLoader(LeafDataset(validation_samples, inference_transform), shuffle=False, **loader_options)
    test_loader = DataLoader(LeafDataset(official_test, inference_transform), shuffle=False, **loader_options)

    device = choose_device()
    print(f"Using device: {device}")
    model = build_model(num_classes=len(CLASS_NAMES), pretrained=not args.no_pretrained).to(device)
    criterion = nn.CrossEntropyLoss(label_smoothing=0.1)
    optimizer = AdamW(model.parameters(), lr=args.learning_rate, weight_decay=1e-4)
    scheduler = CosineAnnealingLR(optimizer, T_max=args.epochs)

    best_validation_accuracy = -1.0
    checkpoint_path = PROJECT_ROOT / "best_model.pth"
    for epoch in range(1, args.epochs + 1):
        train_loss, train_accuracy = run_epoch(model, train_loader, criterion, device, optimizer)
        validation_loss, validation_accuracy = run_epoch(model, validation_loader, criterion, device)
        scheduler.step()
        print(
            f"Epoch {epoch}/{args.epochs} | train loss {train_loss:.4f} | train accuracy {train_accuracy:.2f}% "
            f"| validation loss {validation_loss:.4f} | validation accuracy {validation_accuracy:.2f}%"
        )
        if validation_accuracy > best_validation_accuracy:
            best_validation_accuracy = validation_accuracy
            torch.save({
                "architecture": "efficientnet_b0",
                "class_names": CLASS_NAMES,
                "state_dict": model.state_dict(),
                "validation_accuracy": validation_accuracy,
            }, checkpoint_path)

    checkpoint = torch.load(checkpoint_path, map_location=device, weights_only=True)
    model.load_state_dict(checkpoint["state_dict"])
    metrics, confusion = evaluate(model, test_loader, device)
    metrics["best_validation_accuracy"] = best_validation_accuracy
    metrics["dataset"] = "mohanty/PlantVillage color split (Apple and Tomato only)"
    metrics["architecture"] = "EfficientNet-B0 pretrained on ImageNet"
    (PROJECT_ROOT / "class_names.json").write_text(json.dumps(CLASS_NAMES, indent=2) + "\n")
    (PROJECT_ROOT / "metrics.json").write_text(json.dumps(metrics, indent=2) + "\n")
    save_confusion_matrix(confusion, PROJECT_ROOT / "confusion_matrix.csv")

    print(f"\nMeasured official-test accuracy: {metrics['test_accuracy']:.2f}%")
    print(f"Macro F1: {metrics['macro_f1']:.2f}%")
    print(f"Saved model: {checkpoint_path}")
    print(f"Saved metrics: {PROJECT_ROOT / 'metrics.json'}")
    print(f"Saved confusion matrix: {PROJECT_ROOT / 'confusion_matrix.csv'}")
    if metrics["test_accuracy"] < args.min_test_accuracy:
        print(
            f"Accuracy target not met: {metrics['test_accuracy']:.2f}% is below "
            f"{args.min_test_accuracy:.2f}%. Do not claim 95% accuracy."
        )
        return 2
    print(f"Accuracy target met: at least {args.min_test_accuracy:.2f}% on the official PlantVillage test split.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
