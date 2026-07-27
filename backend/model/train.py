import torch
from torch import nn, optim
from torchvision import transforms
from torch.utils.data import DataLoader
import pandas as pd
import os

from backend.app.model import SkinCNN
from dataset import SkinDataset

# Load metadata
metadata = pd.read_csv("../data/HAM10000_metadata.csv")

# Label encoding
label_map = {
    "akiec": 0,
    "bcc": 1,
    "bkl": 2,
    "df": 3,
    "nv": 4,
    "mel": 5,
    "vasc": 6
}

# Build image paths

image_dir1 = "../data/HAM10000_images_part_1/"
image_dir2 = "../data/HAM10000_images_part_2/"

# Dummy placeholder for image paths and labels

image_paths = []
labels = []

for _, row in metadata.iterrows():
    image_id = row["image_id"]
    label = label_map[row["dx"]]

    path1 = os.path.join(image_dir1, image_id + ".jpg")
    path2 = os.path.join(image_dir2, image_id + ".jpg")

    image_path = path1 if os.path.exists(path1) else path2

    image_paths.append(image_path)
    labels.append(label)

transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor()
])

dataset = SkinDataset(image_paths, labels, transform=transform)
loader = DataLoader(dataset, batch_size=32, shuffle=True)

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print("Using device:", device)
model = SkinCNN(num_classes=7).to(device)

criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)

epochs = 5

for epoch in range(epochs):
    model.train()
    total_loss = 0

    for images, labels in loader:
        images, labels = images.to(device), labels.to(device)

        outputs = model(images)
        loss = criterion(outputs, labels)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        total_loss += loss.item()

        print(f"Epoch {epoch + 1}, Loss: {total_loss:.4f}")

        os.makedirs("saved", exist_ok=True)

        torch.save(model.state_dict(), "saved/skin_model.pt")

        print("Model saved successfully!")