import models
import db


def apply_tax(amount):
    return round(amount * 1.15, 2)


def place_order(oid, total):
    order = models.Order(oid, total)
    db.save(oid, order.with_tax())
    return order
