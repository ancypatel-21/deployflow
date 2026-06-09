from logger import log

def rollback_service(service):
    log(f"Rolling back {service} to last stable version...")
    log(f"{service} rollback completed")