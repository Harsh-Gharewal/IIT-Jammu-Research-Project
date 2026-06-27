import numpy as np
from typing import List, Any


class PerformanceMetrics:
    """Calculate metrics from Section VII"""
    
    @staticmethod
    def end_to_end_latency(requests: List[Any]) -> float:
        """Average E2E latency"""
        return np.mean([r.latency for r in requests])
    
    @staticmethod
    def latency_percentile(requests: List[Any], p: int) -> float:
        """p-th percentile latency"""
        return np.percentile([r.latency for r in requests], p)
    
    @staticmethod
    def latency_jitter(requests: List[Any]) -> float:
        """Standard deviation of latencies"""
        return np.std([r.latency for r in requests])
    
    @staticmethod
    def throughput_rps(requests: List[Any], duration_seconds: float) -> float:
        """Requests per second"""
        return len([r for r in requests if r.completed]) / duration_seconds
    
    @staticmethod
    def rescheduling_count(actions: List[Any]) -> int:
        """Number of non-idle actions"""
        return sum(1 for a in actions if not a.is_idle())
    
    @staticmethod
    def pod_migration_percentage(initial_pods: int, migrated_pods: int) -> float:
        """Percentage of pods rescheduled"""
        return (migrated_pods / initial_pods) * 100