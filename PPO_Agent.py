import torch
import torch.optim as optim

from Network_Architecture import PolicyNetwork, ValueNetwork


class PPOAgent:
    """Proximal Policy Optimization Agent"""
    
    def __init__(
        self,
        state_dim: int,
        action_dim: int,
        learning_rate: float = 3e-4,
        clip_range: float = 0.2,
        entropy_coef: float = 0.0
    ):
        self.policy_network = PolicyNetwork(state_dim, action_dim)
        self.value_network = ValueNetwork(state_dim)
        self.optimizer_policy = optim.Adam(
            self.policy_network.parameters(), 
            lr=learning_rate
        )
        self.optimizer_value = optim.Adam(
            self.value_network.parameters(), 
            lr=learning_rate
        )
        self.clip_range = clip_range
        self.entropy_coef = entropy_coef