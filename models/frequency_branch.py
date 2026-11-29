import torch
import torch.nn as nn


class FrequencyBranch(nn.Module):
    def __init__(self, feature_dim=256):
        super().__init__()
        self.frequency_cnn = nn.Sequential(
            nn.Conv2d(1, 32, kernel_size=3, padding=1), nn.BatchNorm2d(32), nn.ReLU(inplace=True), nn.MaxPool2d(2),
            nn.Conv2d(32, 64, kernel_size=3, padding=1), nn.BatchNorm2d(64), nn.ReLU(inplace=True), nn.MaxPool2d(2),
            nn.Conv2d(64, 128, kernel_size=3, padding=1), nn.BatchNorm2d(128), nn.ReLU(inplace=True),
            nn.AdaptiveAvgPool2d((1, 1))
        )
        self.classifier = nn.Linear(128, feature_dim)
        self.feature_dim = feature_dim

    def forward(self, x):
        grayscale = 0.299 * x[:, 0:1] + 0.587 * x[:, 1:2] + 0.114 * x[:, 2:3]
        fft = torch.fft.fft2(grayscale)
        fft = torch.fft.fftshift(fft, dim=(-2, -1))
        magnitude = torch.log1p(torch.abs(fft))
        features = self.frequency_cnn(magnitude)
        return self.classifier(torch.flatten(features, start_dim=1))
