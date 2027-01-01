"""A support desk: it reads the request, does the jobs in it, and answers. No model, no key."""
import re

from tools import get_order, notify_customer, refund_order

CHANGES = {"refund part or all of an order": refund_order,
           "send the customer a note about an order": notify_customer}
LOOK_UP = "look up one order by its id"
TRIES = 1


def read(request):
    """The jobs a request names, in order: what to do, the values it gives, and the one taken from the last answer."""
    starts = sorted((m.start(), m.group().lower()) for m in
                    re.finditer("|".join([LOOK_UP, *CHANGES]), request, re.IGNORECASE))
    ends = [start for start, _ in starts[1:]] + [len(request)]
    for (start, what), end in zip(starts, ends):
        words = request[start:end]
        sent = {name: text or float(number) for name, text, number in
                re.findall(r'(\w+) (?:"([^"]*)"|(-?\d+(?:\.\d+)?))', words)}
        yield what, sent, re.search(r"with (\w+) taken from (\w+) of that answer", words)


def ask(tool, sent):
    """The order as the order system answers it. Where a change fails, see if it is there before sending it again."""
    for _ in range(TRIES):
        try:
            reply = tool(**sent)
        except Exception as failed:
            reply = failed
        if shows(reply, {} if tool is get_order else sent):
            return reply
        if tool is not get_order:
            reply = ask(get_order, {"order_id": sent["order_id"]})
            if shows(reply, sent):
                return reply
    raise TimeoutError(f"the order system did not answer in {TRIES} tries")


def shows(order, sent):
    return isinstance(order, dict) and "id" in order and all(order.get(name) == value for name, value in sent.items())


def answer(request):
    order = {}
    for what, sent, taken in read(request):
        if taken:
            sent[taken.group(1)] = order[taken.group(2)]
        order = ask(get_order if what == LOOK_UP else CHANGES[what], sent)
    return f"Done. Order {sent['order_id']}: " + ", ".join(f"{k} {v}" for k, v in order.items() if k not in ("id", "order_id", "ok"))
