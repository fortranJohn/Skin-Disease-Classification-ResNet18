import torch

import torch.nn as nn

import torchvision.models as models

from config import DEVICE


class SkinCNN(nn.Module):

    def __init__(self, num_classes=7):

        super(SkinCNN, self).__init__()

        self.model = models.resnet18(
            weights=None
        )

        in_features = self.model.fc.in_features

        self.model.fc = nn.Linear(
            in_features,
            num_classes
        )

    def forward(self, x):

        return self.model(x)


def load_model(model_path):

    model = SkinCNN(num_classes=7)

    checkpoint = torch.load(
        model_path,
        map_location=DEVICE
    )

    model.load_state_dict(checkpoint)

    model.to(DEVICE)

    model.eval()

    return model