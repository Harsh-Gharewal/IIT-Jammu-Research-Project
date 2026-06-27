import numpy as np
from typing import Any, Dict, List


class ApplicationProfiler:
    """Collects execution time profiles for microservices"""
    
    def profile_service(
        self,
        service_name: str,
        nodes: List[Any],
        iterations: int = 5
    ) -> Dict[str, float]:
        """
        Deploy service on each node and measure execution time
        Results: execution_times[node_id] = avg_execution_time
        """
        execution_times = {}
        
        for node in nodes:
            times = []
            for _ in range(iterations):
                # Deploy and run service on node
                execution_time = self.measure_execution_time(service_name, node)
                times.append(execution_time)
            
            # Average execution time for this node
            execution_times[node.node_id] = np.mean(times)
        
        return execution_times
    
    def generate_profiling_report(self) -> Dict:
        """Generate complete profiling data for all services"""
        profiles = {}
        for service in self.msa_application.services:
            profiles[service.name] = self.profile_service(service.name)
        
        return profiles