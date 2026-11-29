import torch
import torch.nn as nn
from torchvision import models

class SpatialBranch(nn.Module):
    def __init__(self, pretrained=True):
        super().__init__()
        weights = models.ResNet50_Weights.DEFAULT if pretrained else None
        self.resnet = models.resnet50(weights=weights)
        self.resnet.fc = nn.Identity()
        self.feature_dim = 2048

    def forward(self, x):
        return self.resnet(x)
