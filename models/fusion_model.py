import torch
import torch.nn as nn
from models.spatial_branch import SpatialBranch
from models.frequency_branch import FrequencyBranch

class FusionModel(nn.Module):
    def __init__(self, num_classes=2, pretrained=True):
        super().__init__()
        self.spatial_branch = SpatialBranch(pretrained=pretrained)
        self.frequency_branch = FrequencyBranch(feature_dim=256)
        self.classifier = nn.Sequential(
            nn.Linear(2048 + 256, 512), nn.ReLU(inplace=True), nn.Dropout(0.4),
            nn.Linear(512, num_classes))

    def forward(self, x):
        spatial_features = self.spatial_branch(x)
        frequency_features = self.frequency_branch(x)
        fused = torch.cat((spatial_features, frequency_features), dim=1)
        return self.classifier(fused)
