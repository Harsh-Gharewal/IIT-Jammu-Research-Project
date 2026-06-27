from Cluster_Monitor import ClusterMonitor

# tests/test_k8s_integration.py

def test_pod_migration():
    """Test graceful pod rescheduling"""
    # Deploy pod on node A
    # Reschedule to node B
    # Assert service availability maintained

def test_cluster_monitoring():
    """Test monitoring system"""
    monitor = ClusterMonitor()
    state = monitor.get_cluster_state()
    assert 'nodes' in state
    assert 'pods' in state