import services
import models


def create(oid, total):
    order = services.place_order(oid, total)
    return {"id": order.oid, "total": order.total}


def is_order(x):
    return isinstance(x, models.Order)
