# Cycle on purpose: models imports services, services imports models.
import services


class Order:
    def __init__(self, oid, total):
        self.oid = oid
        self.total = total

    def with_tax(self):
        return services.apply_tax(self.total)
