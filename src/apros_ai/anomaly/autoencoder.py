import torch.nn as nn
class AE(nn.Module):
    def __init__(self, dim):
        super().__init__()
        self.enc = nn.Sequential(nn.Linear(dim, dim//2), nn.ReLU(), nn.Linear(dim//2, max(4,dim//4)))
        self.dec = nn.Sequential(nn.Linear(max(4,dim//4), dim//2), nn.ReLU(), nn.Linear(dim//2, dim))
    def forward(self, x):
        z = self.enc(x)
        return self.dec(z)
