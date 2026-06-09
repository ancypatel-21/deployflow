import random

def check_health(service):
    healthy = random.random() > 0.15

    return {
        "service": service,
        "healthy": healthy,
        "latency_ms": random.randint(20, 120),
        "error_rate": round(random.uniform(0.0, 0.05), 3),
    }