from .models import Order
from . import payments


def place(oid, total):
    order = Order(oid, total)
    return payments.charge(order)
