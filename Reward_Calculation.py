def calculate_reward(
    latency_before: float,
    latency_after: float,
    penalty_cost: float = 2.0
) -> float:
    """
    Equation (11): Reward = (D_msa^before - D_msa^after) + Penalty_cost
    
    Note: penalty_cost is carefully scaled relative to latency reduction
    - If set too high: agent favors idle actions
    - If set too low: excessive rescheduling
    - In this work: Penalty_cost = 2 (for latency range 100-600 ms)
    """
    latency_improvement = latency_before - latency_after
    penalty = -penalty_cost  # Negative for rescheduling overhead
    
    reward = latency_improvement + penalty
    return reward