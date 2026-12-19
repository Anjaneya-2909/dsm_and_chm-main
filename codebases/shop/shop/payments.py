from .models import Order


def charge(order: Order):
    return {"oid": order.oid, "charged": order.total}
