class Metrics:
    def __init__(self):
        self.total_services = 0
        self.valid_services = 0
        self.failed_services = 0
        self.rollback_count = 0

    def record_validation(self, success: bool):
        self.total_services += 1
        if success:
            self.valid_services += 1
        else:
            self.failed_services += 1

    def record_rollback(self):
        self.rollback_count += 1

    def summary(self):
        print("\n=== Deployment Metrics ===")
        print(f"Total services checked: {self.total_services}")
        print(f"Valid services: {self.valid_services}")
        print(f"Failed services: {self.failed_services}")
        print(f"Rollback actions: {self.rollback_count}")