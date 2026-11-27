import io
import json
import os
from pathlib import Path

import torch
import torch.nn as nn
from PIL import Image
from torchvision import models, transforms


# CNN model - same architecture we used for training
class PlantDiseaseModel(nn.Module):
    def __init__(self, num_classes, dropout_rate=0.5):
        super(PlantDiseaseModel, self).__init__()

        self.conv_block1 = nn.Sequential(
            nn.Conv2d(3, 64, 3, padding=1),
            nn.BatchNorm2d(64),
            nn.ReLU(),
            nn.MaxPool2d(2)
        )
        self.conv_block2 = nn.Sequential(
            nn.Conv2d(64, 128, 3, padding=1),
            nn.BatchNorm2d(128),
            nn.ReLU(),
            nn.MaxPool2d(2)
        )
        self.conv_block3 = nn.Sequential(
            nn.Conv2d(128, 256, 3, padding=1),
            nn.BatchNorm2d(256),
            nn.ReLU(),
            nn.MaxPool2d(2)
        )
        self.conv_block4 = nn.Sequential(
            nn.Conv2d(256, 512, 3, padding=1),
            nn.BatchNorm2d(512),
            nn.ReLU(),
            nn.MaxPool2d(2)
        )
        self.global_avg_pool = nn.AdaptiveAvgPool2d((1, 1))
        self.fc = nn.Sequential(
            nn.Flatten(),
            nn.Linear(512, 256),
            nn.ReLU(),
            nn.Dropout(dropout_rate),
            nn.Linear(256, num_classes)
        )

    def forward(self, x):
        x = self.conv_block1(x)
        x = self.conv_block2(x)
        x = self.conv_block3(x)
        x = self.conv_block4(x)
        x = self.global_avg_pool(x)
        x = self.fc(x)
        return x


# short description for each disease class
DISEASE_INFO = {
    "Apple_scab": {
        "display": "Apple — Apple Scab",
        "description": "A fungal disease caused by Venturia inaequalis. Creates olive-green to dark lesions on leaves and fruits, leading to defoliation in severe cases.",
        "severity": "Moderate", "color": "warning"
    },
    "Apple_Black_rot": {
        "display": "Apple — Black Rot",
        "description": "Caused by Botryosphaeria obtusa. Fruits develop brown lesions that turn black, while leaves show 'frog-eye' spots.",
        "severity": "High", "color": "danger"
    },
    "Apple_Cedar_apple_rust": {
        "display": "Apple — Cedar Apple Rust",
        "description": "A fungal disease that produces bright orange-yellow spots on the upper surface of leaves.",
        "severity": "Moderate", "color": "warning"
    },
    "Apple_healthy": {
        "display": "Apple — Healthy",
        "description": "The leaf looks healthy! Keep up with regular monitoring and good care practices.",
        "severity": "None", "color": "success"
    },
    "Blueberry_healthy": {
        "display": "Blueberry — Healthy",
        "description": "No signs of disease. Maintain proper watering and pruning to keep the plant in good shape.",
        "severity": "None", "color": "success"
    },
    "Cherry_Powdery_mildew": {
        "display": "Cherry — Powdery Mildew",
        "description": "Caused by Podosphaera clandestina. White powdery fungal growth on leaf surfaces causes curling in young leaves.",
        "severity": "Moderate", "color": "warning"
    },
    "Cherry_healthy": {
        "display": "Cherry — Healthy",
        "description": "The cherry leaf looks healthy. Ensure good air circulation and monitor regularly.",
        "severity": "None", "color": "success"
    },
    "Corn_Cercospora_leaf_spot": {
        "display": "Corn — Gray Leaf Spot",
        "description": "Caused by Cercospora zeae-maydis. Creates rectangular gray lesions parallel to leaf veins, reducing grain yield.",
        "severity": "High", "color": "danger"
    },
    "Corn_Common_rust": {
        "display": "Corn — Common Rust",
        "description": "Caused by Puccinia sorghi. Brick-red powdery pustules on both leaf surfaces. Can cause significant yield loss.",
        "severity": "Moderate", "color": "warning"
    },
    "Corn_Northern_Leaf_Blight": {
        "display": "Corn — Northern Leaf Blight",
        "description": "Caused by Exserohilum turcicum. Long grayish-green lesions appear on lower leaves and spread upward.",
        "severity": "High", "color": "danger"
    },
    "Corn_healthy": {
        "display": "Corn — Healthy",
        "description": "The corn leaf is healthy. Keep up with proper irrigation and crop rotation.",
        "severity": "None", "color": "success"
    },
    "Grape_Black_rot": {
        "display": "Grape — Black Rot",
        "description": "Caused by Guignardia bidwellii. Brown circular lesions on leaves; berries shrivel into black mummies.",
        "severity": "High", "color": "danger"
    },
    "Grape_Esca": {
        "display": "Grape — Esca (Black Measles)",
        "description": "A complex fungal disease. Leaves develop tiger-stripe yellowing and berries show dark spots.",
        "severity": "High", "color": "danger"
    },
    "Grape_Leaf_blight": {
        "display": "Grape — Leaf Blight",
        "description": "Dark brown angular lesions appear on leaves, leading to early defoliation.",
        "severity": "Moderate", "color": "warning"
    },
    "Grape_healthy": {
        "display": "Grape — Healthy",
        "description": "The grapevine leaf looks healthy. Regular monitoring and canopy management help prevent disease.",
        "severity": "None", "color": "success"
    },
    "Orange_Haunglongbing": {
        "display": "Orange — Huanglongbing (Citrus Greening)",
        "description": "A serious bacterial disease spread by citrus psyllids. Produces misshapen bitter fruits and blotchy yellowing of leaves.",
        "severity": "Critical", "color": "danger"
    },
    "Peach_Bacterial_spot": {
        "display": "Peach — Bacterial Spot",
        "description": "Caused by Xanthomonas arboricola. Creates dark angular lesions on leaves and sunken cracked spots on fruit.",
        "severity": "Moderate", "color": "warning"
    },
    "Peach_healthy": {
        "display": "Peach — Healthy",
        "description": "The peach leaf is healthy. Keep up preventive care during dormancy.",
        "severity": "None", "color": "success"
    },
    "Pepper_Bacterial_spot": {
        "display": "Pepper — Bacterial Spot",
        "description": "Caused by Xanthomonas campestris. Small water-soaked spots with yellow halos on leaves and fruit.",
        "severity": "Moderate", "color": "warning"
    },
    "Pepper_healthy": {
        "display": "Pepper — Healthy",
        "description": "The pepper leaf is healthy. Avoid overhead watering to prevent bacterial diseases.",
        "severity": "None", "color": "success"
    },
    "Potato_Early_blight": {
        "display": "Potato — Early Blight",
        "description": "Caused by Alternaria solani. Brown lesions with concentric rings (target pattern) appear on older leaves first.",
        "severity": "Moderate", "color": "warning"
    },
    "Potato_Late_blight": {
        "display": "Potato — Late Blight",
        "description": "Caused by Phytophthora infestans — the same pathogen from the Irish Famine. Rapidly spreads water-soaked lesions in cool wet weather.",
        "severity": "Critical", "color": "danger"
    },
    "Potato_healthy": {
        "display": "Potato — Healthy",
        "description": "The potato leaf is healthy. Watch out during cool wet weather when blight risk is highest.",
        "severity": "None", "color": "success"
    },
    "Raspberry_healthy": {
        "display": "Raspberry — Healthy",
        "description": "The raspberry leaf looks healthy. Remove old canes after harvest to reduce disease pressure.",
        "severity": "None", "color": "success"
    },
    "Soybean_healthy": {
        "display": "Soybean — Healthy",
        "description": "The soybean leaf is healthy. Practice crop rotation and scout regularly.",
        "severity": "None", "color": "success"
    },
    "Squash_Powdery_mildew": {
        "display": "Squash — Powdery Mildew",
        "description": "Caused by Podosphaera xanthii. White powdery patches on leaves reduce photosynthesis.",
        "severity": "Moderate", "color": "warning"
    },
    "Strawberry_Leaf_scorch": {
        "display": "Strawberry — Leaf Scorch",
        "description": "Caused by Diplocarpon earlianum. Dark purple spots with reddish borders merge and make the leaf look scorched.",
        "severity": "Moderate", "color": "warning"
    },
    "Strawberry_healthy": {
        "display": "Strawberry — Healthy",
        "description": "The strawberry leaf is healthy. Remove old leaves between seasons to keep it clean.",
        "severity": "None", "color": "success"
    },
    "Tomato_Bacterial_spot": {
        "display": "Tomato — Bacterial Spot",
        "description": "Caused by Xanthomonas vesicatoria. Water-soaked spots with yellow halos on leaves and fruit turn dark and cause defoliation.",
        "severity": "Moderate", "color": "warning"
    },
    "Tomato_Early_blight": {
        "display": "Tomato — Early Blight",
        "description": "Caused by Alternaria solani. Dark concentric-ringed lesions with yellow halos start on older leaves and spread upward.",
        "severity": "Moderate", "color": "warning"
    },
    "Tomato_Late_blight": {
        "display": "Tomato — Late Blight",
        "description": "Caused by Phytophthora infestans. Rapidly spreading dark water-soaked lesions can destroy whole plants in days.",
        "severity": "Critical", "color": "danger"
    },
    "Tomato_Leaf_Mold": {
        "display": "Tomato — Leaf Mold",
        "description": "Caused by Passalora fulva. Pale yellow spots on top and olive-green velvety mold on the underside. Common in greenhouses.",
        "severity": "Moderate", "color": "warning"
    },
    "Tomato_Septoria_leaf_spot": {
        "display": "Tomato — Septoria Leaf Spot",
        "description": "Caused by Septoria lycopersici. Many small circular spots with gray centers and dark borders; starts on lower leaves.",
        "severity": "Moderate", "color": "warning"
    },
    "Tomato_Spider_mites": {
        "display": "Tomato — Spider Mites",
        "description": "Tiny mites cause stippled, bronzed leaves with fine webbing. Heavy infestations lead to leaf drop.",
        "severity": "High", "color": "danger"
    },
    "Tomato_Target_Spot": {
        "display": "Tomato — Target Spot",
        "description": "Caused by Corynespora cassiicola. Circular target-like lesions on leaves, stems, and fruits in warm humid conditions.",
        "severity": "Moderate", "color": "warning"
    },
    "Tomato_Yellow_Leaf_Curl_Virus": {
        "display": "Tomato — Yellow Leaf Curl Virus",
        "description": "Transmitted by whiteflies. Plants show upward leaf curling, yellowing, and stunting with little to no fruit.",
        "severity": "Critical", "color": "danger"
    },
    "Tomato_mosaic_virus": {
        "display": "Tomato — Mosaic Virus",
        "description": "Caused by Tomato Mosaic Virus. Leaves show a mosaic of light and dark green mottling with distorted growth.",
        "severity": "High", "color": "danger"
    },
    "Tomato_healthy": {
        "display": "Tomato — Healthy",
        "description": "The tomato leaf is healthy! Keep watering consistently and watch for early signs of disease.",
        "severity": "None", "color": "success"
    },
    "unknown": {
        "display": "Unknown",
        "description": "Could not identify this leaf. Try a clearer, well-lit photo of a single leaf.",
        "severity": "Unknown", "color": "secondary"
    }
}


# EfficientNet-B0 uses ImageNet normalization.  Training uses the same values.
INFERENCE_TRANSFORM = transforms.Compose([
    transforms.Resize(256),
    transforms.CenterCrop(224),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
])


def get_inference_transform():
    return INFERENCE_TRANSFORM


def build_model(num_classes, pretrained=False):
    """Create the exact EfficientNet-B0 architecture used by training and inference."""
    weights = models.EfficientNet_B0_Weights.DEFAULT if pretrained else None
    model = models.efficientnet_b0(weights=weights)
    input_features = model.classifier[1].in_features
    model.classifier[1] = nn.Linear(input_features, num_classes)
    return model


def get_disease_info(class_name):
    if class_name in DISEASE_INFO:
        return DISEASE_INFO[class_name]
    return DISEASE_INFO["unknown"]


def _choose_device():
    if torch.cuda.is_available():
        return torch.device("cuda")
    if torch.backends.mps.is_available():
        return torch.device("mps")
    return torch.device("cpu")


def _load_class_names(search_root):
    for path in search_root:
        if path.is_file():
            try:
                data = json.loads(path.read_text())
            except (OSError, json.JSONDecodeError):
                continue
            if isinstance(data, list) and data and all(isinstance(item, str) for item in data):
                return data
    return []


def load_model(model_dir):
    """Load only the verified EfficientNet checkpoint created by training.py.

    Old synthetic-model weights are intentionally rejected.  Returning a random or
    colour-heuristic prediction would misrepresent the model's accuracy.
    """
    model_dir = Path(model_dir)
    project_root = model_dir.parent.parent
    device = _choose_device()
    roots = [model_dir, model_dir.parent, project_root]
    fallback_class_names = _load_class_names([root / "class_names.json" for root in roots])

    for root in roots:
        checkpoint_path = root / "best_model.pth"
        if not checkpoint_path.is_file():
            continue
        try:
            checkpoint = torch.load(checkpoint_path, map_location=device, weights_only=True)
            if not isinstance(checkpoint, dict) or checkpoint.get("architecture") != "efficientnet_b0":
                print(f"WARNING: Ignoring legacy or invalid model at {checkpoint_path}. Retrain with training.py.")
                continue
            class_names = checkpoint.get("class_names")
            state_dict = checkpoint.get("state_dict")
            if not isinstance(class_names, list) or not class_names or not isinstance(state_dict, dict):
                raise ValueError("checkpoint is missing class_names or state_dict")
            model = build_model(len(class_names), pretrained=False)
            model.load_state_dict(state_dict)
            model.to(device)
            model.eval()
            return model, class_names, device, False
        except (OSError, RuntimeError, ValueError, TypeError) as error:
            print(f"WARNING: Could not load model from {checkpoint_path}: {error}")

    return None, fallback_class_names, device, True


def predict(image_bytes, model, class_names, device):
    """Run the neural network and return its measured softmax probability."""
    if model is None:
        raise RuntimeError("No trained model is available. Train the Apple and Tomato model first.")
    with Image.open(io.BytesIO(image_bytes)) as opened_image:
        image = opened_image.convert("RGB")
    image_tensor = INFERENCE_TRANSFORM(image).unsqueeze(0).to(device)
    with torch.no_grad():
        probabilities = torch.softmax(model(image_tensor), dim=1)[0]
    confidence, index = torch.max(probabilities, dim=0)
    class_name = class_names[index.item()]
    info = get_disease_info(class_name)
    return {
        "class_name": class_name,
        "display_name": info["display"],
        "confidence": round(float(confidence.item() * 100), 2),
        "description": info["description"],
        "severity": info["severity"],
        "color": info["color"],
    }


def demo_predict(image_bytes, class_names):
    """Do not fabricate a diagnosis when no trained model is available."""
    info = DISEASE_INFO["unknown"]
    return {
        "class_name": "unknown",
        "display_name": info["display"],
        "confidence": 0.0,
        "description": "No trained Apple and Tomato model is available. Run training.py before analysing images.",
        "severity": info["severity"],
        "color": info["color"],
    }

