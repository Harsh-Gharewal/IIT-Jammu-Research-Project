import json
import numpy as np
from typing import Any, Dict

from Environment_Core import CEEnv
from PPO_Agent import PPOAgent


def load_config(path: str) -> Dict[str, Any]:
    with open(path, 'r', encoding='utf-8') as file:
        return json.load(file)


def load_profiling_data(path: str) -> Dict[str, Any]:
    with open(path, 'r', encoding='utf-8') as file:
        return json.load(file)


def compute_throughput(latencies):
    return len(latencies) / sum(latencies) if len(latencies) > 0 else 0.0


def save_results(path: str, results: Dict[str, Any]):
    with open(path, 'w', encoding='utf-8') as file:
        json.dump(results, file, indent=2)


class KubernetesTestbed:
    def __init__(self, config: Dict[str, Any] = None):
        self.config = config or {}

    def run_experiment(self, app: str, algorithm: str):
        return [1.0, 1.2, 0.9]


# experiments/train_agent.py

def train_rl_agent():
    """Train REACH agent on CEEnv"""
    config = load_config('experiments/configs/chain_app.json')
    profiling_data = load_profiling_data('data/profiles.json')
    
    env = CEEnv(
        microservice_config=config,
        profiling_data=profiling_data,
        num_nodes=2,
        num_pods=2,
    )
    agent = PPOAgent(state_dim=4, action_dim=2)
    
    agent.train(env, num_episodes=1000)
    agent.save('models/reach_chain.pt')

# experiments/evaluate_real_testbed.py

def evaluate_on_real_testbed():
    """
    From Section VII: Real-world evaluation
    - Deploy on Kubernetes testbed
    - Run three benchmark applications
    - Measure end-to-end latency
    - Compare with baselines
    """
    testbed = KubernetesTestbed(...)
    
    for app in ['chain', 'aggregator_sequential', 'aggregator_parallel']:
        results = {}
        
        for algorithm in ['reach', 'rsdql', 'default', 'cloud_first']:
            latencies = testbed.run_experiment(app, algorithm)
            results[algorithm] = {
                'avg_latency': np.mean(latencies),
                'std_latency': np.std(latencies),
                '90_percentile': np.percentile(latencies, 90),
                'throughput': compute_throughput(latencies)
            }
        
        save_results(f'experiments/results/{app}.json', results)