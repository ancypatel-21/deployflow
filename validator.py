import random

def validate_service(service):
    checks = {
        "image_present": random.random() > 0.05,
        "config_valid": random.random() > 0.10,
        "dependency_ready": random.random() > 0.08,
        "health_check_passed": random.random() > 0.12,
    }

    passed = all(checks.values())

    return {
        "service": service,
        "passed": passed,
        "checks": checks,
    }