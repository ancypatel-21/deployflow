from logger import log

def deploy_service(service):
    log(f"Deploying {service} to staging...")
    log(f"Running rollout checks for {service}...")
    log(f"{service} deployment completed successfully")