from validator import validate_service
from rollout import deploy_service
from rollback import rollback_service
from metrics import Metrics
from logger import log
from planner import choose_strategy
from health import check_health

services = [
    "auth-service",
    "billing-service",
    "notification-service",
    "analytics-service",
    "search-service",
]

metrics = Metrics()

log("DeployFlow Automation Suite started")

for service in services:
    strategy = choose_strategy(service)
    log(f"Selected rollout strategy for {service}: {strategy}")

    health = check_health(service)
    log(
        f"Health check for {service}: "
        f"{'PASS' if health['healthy'] else 'FAIL'} "
        f"(latency={health['latency_ms']}ms, error_rate={health['error_rate']})"
    )

    result = validate_service(service)
    passed = result["passed"] and health["healthy"]

    metrics.record_validation(passed)

    log(f"Validation result for {service}: {'PASS' if passed else 'FAIL'}")

    if passed:
        deploy_service(service)
    else:
        rollback_service(service)
        metrics.record_rollback()

metrics.summary()
log("DeployFlow pipeline completed")