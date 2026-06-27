import torch
from typing import Dict


def select_action(
    agent,
    state: Dict,
    deterministic: bool = False
) -> int:
    """Select action during deployment."""
    state_tensor = torch.FloatTensor(agent.state_to_tensor(state))

    with torch.no_grad():
        dist = agent.policy_network(state_tensor)

    if deterministic:
        action = dist.logits.argmax()
    else:
        action = dist.sample()

    return action.item()