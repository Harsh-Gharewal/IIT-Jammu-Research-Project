import torch
import numpy as np
from typing import List

from Environment_Core import CEEnv


def train(
    agent,
    env: CEEnv,
    num_episodes: int = 1000,
    max_steps_per_episode: int = 100,
    batch_size: int = 64
):
    """
    Training procedure for PPO agent
    Reference: Section IV and Table V hyperparameters
    """
    
    for episode in range(num_episodes):
        state = env.reset()
        episode_rewards = []
        states, actions, old_probs, rewards = [], [], [], []
        
        # Collect trajectories
        for step in range(max_steps_per_episode):
            # Get valid actions with masking
            valid_actions_mask = env.get_valid_actions(state)
            
            # Select action
            state_tensor = torch.FloatTensor(agent.state_to_tensor(state))
            dist = agent.policy_network(state_tensor)
            
            # Apply action masking
            if valid_actions_mask is not None:
                dist_logits = dist.logits.clone()
                dist_logits[~valid_actions_mask] = -1e10
                dist = torch.distributions.Categorical(logits=dist_logits)
            
            action = dist.sample()
            old_prob = dist.log_prob(action)
            
            # Take step in environment
            next_state, reward, done, info = env.step(action.item())
            
            states.append(state_tensor)
            actions.append(action)
            old_probs.append(old_prob)
            rewards.append(reward)
            episode_rewards.append(reward)
            
            state = next_state
            
            if done or (env.is_idle_action(action.item())):
                break
        
        # Compute returns (n-step returns)
        returns = compute_returns(rewards)
        
        # Update policy and value networks
        update_policy(agent, states, actions, old_probs, returns, batch_size)
        
        if episode % 10 == 0:
            print(f"Episode {episode}, Avg Reward: {np.mean(episode_rewards):.4f}")

def compute_returns(rewards: List[float], gamma: float = 0.99) -> torch.Tensor:
    """Compute discounted returns."""
    returns = []
    cumulative = 0.0
    for reward in reversed(rewards):
        cumulative = reward + gamma * cumulative
        returns.insert(0, cumulative)
    return torch.FloatTensor(returns)

def update_policy(
    agent,
    states: List[torch.Tensor],
    actions: List[int],
    old_probs: List[torch.Tensor],
    returns: torch.Tensor,
    batch_size: int
):
    """PPO update using clipping mechanism"""
    states = torch.stack(states)
    actions = torch.stack(actions)
    old_probs = torch.stack(old_probs)
    
    # Compute advantages
    values = agent.value_network(states).squeeze()
    advantages = returns - values.detach()
    
    # Update network with mini-batches
    num_batches = (len(states) + batch_size - 1) // batch_size
    
    for batch_idx in range(num_batches):
        start = batch_idx * batch_size
        end = min((batch_idx + 1) * batch_size, len(states))
        
        batch_states = states[start:end]
        batch_actions = actions[start:end]
        batch_old_probs = old_probs[start:end]
        batch_advantages = advantages[start:end]
        batch_returns = returns[start:end]
        
        # Policy loss with clipping
        dist = agent.policy_network(batch_states)
        new_probs = dist.log_prob(batch_actions)
        ratio = torch.exp(new_probs - batch_old_probs)
        
        surr1 = ratio * batch_advantages
        surr2 = torch.clamp(ratio, 1 - agent.clip_range, 1 + agent.clip_range) * batch_advantages
        policy_loss = -torch.min(surr1, surr2).mean()
        
        # Value loss
        value_loss = torch.nn.functional.mse_loss(
            agent.value_network(batch_states).squeeze(),
            batch_returns
        )
        
        # Total loss
        total_loss = policy_loss + 0.5 * value_loss
        
        agent.optimizer_policy.zero_grad()
        agent.optimizer_value.zero_grad()
        total_loss.backward()
        agent.optimizer_policy.step()
        agent.optimizer_value.step()