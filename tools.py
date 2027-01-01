"""The desk's three tools."""
import shop


def get_order(order_id):
    return shop.send("get_order", order_id=order_id)


def refund_order(**sent):
    return shop.send("refund_order", **sent)


def notify_customer(**sent):
    return shop.send("notify_customer", **sent)
