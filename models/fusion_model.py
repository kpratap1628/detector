import torch
import torch.nn as nn
from models.spatial_branch import SpatialBranch
from models.frequency_branch import FrequencyBranch

class FusionModel(nn.Module):
    def __init__(self,num_classes=2,pretrained=True):
        super().__init__()
        self.spatial_branch=SpatialBranch(pretrained=pretrained)
        self.frequency_branch=FrequencyBranch(feature_dim=256)
        self.register_buffer("mean",torch.tensor([0.485,0.456,0.406]).view(1,3,1,1))
        self.register_buffer("std",torch.tensor([0.229,0.224,0.225]).view(1,3,1,1))
        self.fusion=nn.Sequential(nn.Linear(2304,512),nn.BatchNorm1d(512),nn.ReLU(inplace=True),nn.Dropout(0.4),nn.Linear(512,128),nn.ReLU(inplace=True),nn.Dropout(0.3))
        self.classifier=nn.Linear(128,num_classes)
    def forward(self,x):
        s=self.spatial_branch((x-self.mean)/self.std)
        f=self.frequency_branch(x)
        return self.classifier(self.fusion(torch.cat((s,f),dim=1)))
