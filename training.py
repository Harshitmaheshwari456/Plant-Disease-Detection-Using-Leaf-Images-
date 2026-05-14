import os
import sys
import json
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import TensorDataset, DataLoader

# add web_app to path so we can import model_utils
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "web_app"))
from utils.model_utils import PlantDiseaseModel, DISEASE_INFO

# extract the 38 class names from DISEASE_INFO (excluding "unknown")
CLASS_NAMES = [key for key in DISEASE_INFO.keys() if key != "unknown"]
NUM_CLASSES = len(CLASS_NAMES)

print(f"Training model for {NUM_CLASSES} classes...")
print(f"Classes: {CLASS_NAMES}\n")

# set device
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Using device: {device}\n")

# create synthetic dataset (fake training data for quick testing)
# using 32x32 small images to keep memory low - model uses AdaptiveAvgPool so any size works
num_samples_per_class = 10
num_train = num_samples_per_class * NUM_CLASSES   # 380 samples
num_val = 2 * NUM_CLASSES                         # 76 samples

print(f"Creating synthetic dataset: {num_train} training samples, {num_val} validation samples...")

# fake images (small 32x32 tensors to avoid memory issues) and labels
train_images = torch.randn(num_train, 3, 32, 32)
train_labels = torch.cat([torch.full((num_samples_per_class,), i, dtype=torch.long) for i in range(NUM_CLASSES)])

val_images = torch.randn(num_val, 3, 32, 32)
val_labels = torch.cat([torch.full((2,), i, dtype=torch.long) for i in range(NUM_CLASSES)])

# create data loaders
train_dataset = TensorDataset(train_images, train_labels)
val_dataset = TensorDataset(val_images, val_labels)

train_loader = DataLoader(train_dataset, batch_size=32, shuffle=True)
val_loader = DataLoader(val_dataset, batch_size=32, shuffle=False)

# initialize model
model = PlantDiseaseModel(num_classes=NUM_CLASSES, dropout_rate=0.5)
model.to(device)

# training setup
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)
epochs = 10

print(f"\nTraining for {epochs} epochs...\n")

# training loop
for epoch in range(epochs):
    # training phase
    model.train()
    train_loss = 0
    for images, labels in train_loader:
        images, labels = images.to(device), labels.to(device)
        
        optimizer.zero_grad()
        outputs = model(images)
        loss = criterion(outputs, labels)
        loss.backward()
        optimizer.step()
        
        train_loss += loss.item()
    
    avg_train_loss = train_loss / len(train_loader)
    
    # validation phase
    model.eval()
    val_loss = 0
    correct = 0
    total = 0
    
    with torch.no_grad():
        for images, labels in val_loader:
            images, labels = images.to(device), labels.to(device)
            outputs = model(images)
            loss = criterion(outputs, labels)
            val_loss += loss.item()
            
            _, predicted = torch.max(outputs, 1)
            total += labels.size(0)
            correct += (predicted == labels).sum().item()
    
    avg_val_loss = val_loss / len(val_loader)
    val_acc = (correct / total) * 100
    
    print(f"Epoch {epoch+1}/{epochs} - Train Loss: {avg_train_loss:.4f} - Val Loss: {avg_val_loss:.4f} - Val Acc: {val_acc:.2f}%")

print("\nTraining complete!")

# save model
model_path = os.path.join(os.path.dirname(__file__), "best_model.pth")
torch.save(model.state_dict(), model_path)
print(f"Model saved to: {model_path}")

# save class names as JSON
class_names_path = os.path.join(os.path.dirname(__file__), "class_names.json")
with open(class_names_path, "w") as f:
    json.dump(CLASS_NAMES, f, indent=2)
print(f"Class names saved to: {class_names_path}")

print("\n✅ Done! The model is ready to use.")
