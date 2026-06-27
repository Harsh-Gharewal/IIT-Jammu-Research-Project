import torch
import torch.nn as nn


class PolicyNetwork(nn.Module):
    """Policy network π(a|s; θ_π)"""
    
    def __init__(self, state_dim: int, action_dim: int):
        super().__init__()
        # From Table V: 2 fully connected layers for policy network
        self.fc1 = nn.Linear(state_dim, 128)
        self.fc2 = nn.Linear(128, 128)
        self.output = nn.Linear(128, action_dim)
        
    def forward(self, state: torch.Tensor) -> torch.distributions.Categorical:
        x = torch.relu(self.fc1(state))
        x = torch.relu(self.fc2(x))
        logits = self.output(x)
        return torch.distributions.Categorical(logits=logits)


class ValueNetwork(nn.Module):
    """Value network for advantage estimation"""
    
    def __init__(self, state_dim: int):
        super().__init__()
        # From Table V: 2 fully connected layers for value network
        self.fc1 = nn.Linear(state_dim, 128)
        self.fc2 = nn.Linear(128, 128)
        self.output = nn.Linear(128, 1)
        
    def forward(self, state: torch.Tensor) -> torch.Tensor:
        x = torch.relu(self.fc1(state))
        x = torch.relu(self.fc2(x))
        value = self.output(x)
        return value