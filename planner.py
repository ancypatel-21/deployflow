def choose_strategy(service):
    if "billing" in service:
        return "blue-green"
    if "analytics" in service or "search" in service:
        return "rolling"
    return "canary"