import base64
import io
import json
import os
from pathlib import Path

import torch
import torch.nn as nn
from PIL import Image
from torchvision import models, transforms

from .farmer_guides import build_farmer_report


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


TREATMENT_TIPS = {
    "Apple_scab": "Prune infected leaves and fallen debris; apply a protective fungicide (e.g., captan or sulfur) early in the growing season and improve canopy airflow.",
    "Apple_Black_rot": "Remove mummified fruit and dead wood, prune cankers, and apply recommended fungicides during wet spring weather.",
    "Apple_Cedar_apple_rust": "Remove nearby juniper/cedar hosts if possible, prune affected leaves, and use rust-resistant apple varieties or preventive fungicides.",
    "Apple_healthy": "No treatment needed. Continue regular watering, balanced fertilization, and periodic leaf inspection.",
    "Tomato_Bacterial_spot": "Avoid overhead watering, remove heavily infected leaves, sanitize tools, and apply copper-based bactericides if needed.",
    "Tomato_Early_blight": "Mulch around the base to prevent soil splash, prune lower affected leaves, and rotate crops; use a copper or chlorothalonil fungicide if spreading.",
    "Tomato_Late_blight": "Remove and destroy infected plants immediately to prevent rapid spread; avoid wet foliage and apply targeted fungicides.",
    "Tomato_Leaf_Mold": "Increase greenhouse/garden ventilation, reduce humidity, water at soil level, and remove lower infected leaves.",
    "Tomato_Septoria_leaf_spot": "Remove spotted lower leaves, water at the base, mulch soil, and practice 2–3 year crop rotation.",
    "Tomato_Spider_mites": "Rinse undersides of leaves with water, introduce predatory mites, or apply insecticidal soap / neem oil.",
    "Tomato_Target_Spot": "Improve air circulation, avoid overhead irrigation, remove infected foliage, and apply appropriate fungicides.",
    "Tomato_Yellow_Leaf_Curl_Virus": "Control whitefly vectors using sticky traps or neem oil, and remove infected plants early to protect healthy crops.",
    "Tomato_mosaic_virus": "Wash hands and disinfect tools after handling plants, remove infected plants, and use resistant tomato cultivars.",
    "Tomato_healthy": "No treatment needed. Maintain consistent watering at the root zone and monitor regularly for pests.",
}


def get_treatment_tip(class_name):
    return TREATMENT_TIPS.get(
        class_name,
        "Isolate affected foliage, avoid overhead watering, and consult local agricultural extension guidelines.",
    )


import numpy as np


def validate_leaf_image(image):
    """Stage 1: Verify the image contains a plant leaf before running disease classification."""
    width, height = image.size
    if width < 64 or height < 64:
        return False, "invalid", "Image resolution is too low. Please upload a clear leaf photo."

    # Resize for fast HSV analysis
    small = image.resize((128, 128))
    hsv = np.array(small.convert("HSV"), dtype=np.float32)
    h = hsv[:, :, 0] * (360.0 / 255.0)
    s = hsv[:, :, 1] / 255.0
    v = hsv[:, :, 2] / 255.0

    # Foliage hues: green (60-170 deg) + yellow/brown diseased leaf hues (25-60 deg)
    green_mask = (h >= 55) & (h <= 170) & (s >= 0.15) & (v >= 0.12)
    diseased_leaf_mask = (h >= 22) & (h < 55) & (s >= 0.20) & (v >= 0.15)

    green_ratio = float(np.mean(green_mask))
    foliage_ratio = float(np.mean(green_mask | diseased_leaf_mask))

    if green_ratio < 0.06 and foliage_ratio < 0.12:
        return (
            False,
            "invalid",
            "No plant leaf detected. Please upload a clear image of a supported Apple or Tomato leaf.",
        )

    return True, "ok", ""


def generate_gradcam(model, image_tensor, orig_image, class_idx):
    """Compute a real Grad-CAM attention overlay from the last conv block of EfficientNet-B0."""
    activations = []
    gradients = []

    target_layer = model.features[-1]
    fwd_handle = target_layer.register_forward_hook(lambda m, inp, out: activations.append(out))
    bwd_handle = target_layer.register_full_backward_hook(lambda m, gin, gout: gradients.append(gout[0]))

    try:
        model.zero_grad()
        logits = model(image_tensor)
        logits[0, class_idx].backward()

        act = activations[0].detach()[0]       # (C, H, W)
        grad = gradients[0].detach()[0]        # (C, H, W)
        weights = grad.mean(dim=(1, 2), keepdim=True)
        cam = torch.relu((weights * act).sum(dim=0))
        cam_np = cam.cpu().numpy()
        if cam_np.max() > 0:
            cam_np = cam_np / cam_np.max()

        # Resize heatmap to match original image
        w, h = orig_image.size
        cam_img = Image.fromarray((cam_np * 255).astype(np.uint8)).resize((w, h), Image.BILINEAR)
        heat = np.array(cam_img, dtype=np.float32) / 255.0

        # Simple jet-like RGB colormap (blue -> green -> yellow -> red)
        r = np.clip(1.5 - np.abs(4.0 * heat - 3.0), 0, 1)
        g = np.clip(1.5 - np.abs(4.0 * heat - 2.0), 0, 1)
        b = np.clip(1.5 - np.abs(4.0 * heat - 1.0), 0, 1)
        heatmap_rgb = (np.stack([r, g, b], axis=-1) * 255).astype(np.uint8)

        orig_np = np.array(orig_image, dtype=np.float32)
        overlay = np.clip(0.58 * orig_np + 0.42 * heatmap_rgb.astype(np.float32), 0, 255).astype(np.uint8)

        buf = io.BytesIO()
        Image.fromarray(overlay).save(buf, format="PNG")
        return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode("ascii")
    finally:
        fwd_handle.remove()
        bwd_handle.remove()


def estimate_affected_area(image):
    """Estimate the percentage of visible leaf area showing necrotic/chlorotic lesions."""
    small = image.resize((128, 128))
    hsv = np.array(small.convert("HSV"), dtype=np.float32)
    h = hsv[:, :, 0] * (360.0 / 255.0)
    s = hsv[:, :, 1] / 255.0
    v = hsv[:, :, 2] / 255.0

    healthy_green = (h >= 60) & (h <= 170) & (s >= 0.15) & (v >= 0.12)
    lesion_mask = (h >= 15) & (h < 60) & (s >= 0.18) & (v >= 0.12)
    total_leaf = np.sum(healthy_green | lesion_mask)
    if total_leaf == 0:
        return 0.0
    return round(float(np.sum(lesion_mask) / total_leaf * 100.0), 1)


SIMPLE_DISEASE_NOTES = {
    "Apple_scab": "Dark olive or brown spots appear on the leaves. Leaves may turn yellow and fall off early.",
    "Apple_Black_rot": "Brown spots with purple edges appear on leaves, and fruits can rot and turn black.",
    "Apple_Cedar_apple_rust": "Bright orange-yellow spots appear on the top of apple leaves.",
    "Apple_healthy": "This apple leaf looks completely healthy with no signs of disease.",
    "Tomato_Bacterial_spot": "Small dark water-soaked spots appear on leaves and can spread during rain.",
    "Tomato_Early_blight": "Dark brown spots with ring-like circles appear on older lower leaves first.",
    "Tomato_Late_blight": "Large dark wet-looking patches appear on leaves and can spread very fast.",
    "Tomato_Leaf_Mold": "Yellow patches appear on top of the leaf with fuzzy olive-green mold underneath.",
    "Tomato_Septoria_leaf_spot": "Many small round spots with dark edges and gray centers appear on lower leaves.",
    "Tomato_Spider_mites": "Tiny yellow dots appear on leaves, often with very fine webs underneath.",
    "Tomato_Target_Spot": "Brown round spots with ring patterns appear on leaves and weaken the plant.",
    "Tomato_Yellow_Leaf_Curl_Virus": "Leaves curl upward, turn yellow, and the plant stops growing properly.",
    "Tomato_mosaic_virus": "Leaves show patchy light and dark green colors and may curl or look twisted.",
    "Tomato_healthy": "This tomato leaf looks completely healthy with no signs of disease.",
}


def get_simple_description(class_name, fallback):
    return SIMPLE_DISEASE_NOTES.get(class_name, fallback)


def predict(image_bytes, model, class_names, device):
    """Two-stage pipeline: Stage 1 leaf validation -> Stage 2 CNN disease classification."""
    if model is None:
        raise RuntimeError("No trained model is available. Train the Apple and Tomato model first.")
    with Image.open(io.BytesIO(image_bytes)) as opened_image:
        image = opened_image.convert("RGB")

    is_valid, status, msg = validate_leaf_image(image)
    if not is_valid:
        return {
            "validation_failed": True,
            "class_name": status,
            "error": msg,
        }

    image_tensor = INFERENCE_TRANSFORM(image).unsqueeze(0).to(device)
    with torch.no_grad():
        probabilities = torch.softmax(model(image_tensor), dim=1)[0]

    # Check prediction entropy / confidence to abstain on unsupported plants
    entropy = float(-torch.sum(probabilities * torch.log(probabilities + 1e-8)).item())
    top_k = min(3, len(class_names))
    top_probs, top_indices = torch.topk(probabilities, k=top_k)

    confidence = top_probs[0]
    if float(confidence.item()) < 0.45 or entropy > 1.85:
        return {
            "validation_failed": True,
            "class_name": "unsupported",
            "error": "This plant type is currently not supported. Please upload an Apple or Tomato leaf.",
        }
    index = top_indices[0]
    class_name = class_names[index.item()]
    info = get_disease_info(class_name)

    top_predictions = []
    for prob, idx in zip(top_probs, top_indices):
        cname = class_names[idx.item()]
        cinfo = get_disease_info(cname)
        top_predictions.append({
            "class_name": cname,
            "display_name": cinfo["display"],
            "confidence": round(float(prob.item() * 100), 2),
        })

    gradcam_image = None
    try:
        gradcam_image = generate_gradcam(model, image_tensor, image, index.item())
    except Exception:
        gradcam_image = None

    affected_area_pct = 0.0 if "healthy" in class_name.lower() else estimate_affected_area(image)
    confidence_pct = round(float(confidence.item() * 100), 2)
    farmer_report = build_farmer_report(
        class_name=class_name,
        severity=info["severity"],
        confidence_pct=confidence_pct,
        affected_area_pct=affected_area_pct,
    )

    return {
        "class_name": class_name,
        "display_name": info["display"],
        "confidence": confidence_pct,
        "description": get_simple_description(class_name, info["description"]),
        "severity": info["severity"],
        "color": info["color"],
        "affected_area_pct": affected_area_pct,
        "treatment": get_treatment_tip(class_name),
        "top_predictions": top_predictions,
        "gradcam_image": gradcam_image,
        "farmer_report": farmer_report,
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
        "treatment": "Train the model with python training.py to enable live disease diagnosis and care recommendations.",
        "top_predictions": [],
        "farmer_report": build_farmer_report(
            class_name="unknown",
            severity="Unknown",
            confidence_pct=0.0,
            affected_area_pct=0.0,
        ),
    }

