"""A small back office agent with rules and no model. It reads one request, calls the payment
tools over MCP, and prints what it did."""
import asyncio
import json
import os
import re
import sys

from mcp import Client

WRITES = {
    "give part of a payment back": "refund_payment",
    "tell a customer about their refund": "notify_customer",
    "tick a ledger entry off": "match_entry",
    "record a refund in the books": "post_ledger_entry",
}
READS = {
    "look up the payment that paid for an order": "find_payment",
    "look up the open ledger entry of a payment": "find_ledger_entry",
    "look up the last refund made on a payment": "get_last_refund",
}


def pick(names, text):
    return next((tool for words, tool in names.items() if words in text.lower()), None)


def values(text):
    found = {k: v for k, v in re.findall(r'(\w+) "([^"]*)"', text)}
    amount = re.search(r"amount (\d+)", text)
    if amount:
        found["amount"] = int(amount.group(1))
    return found


async def call(tools, name, arguments):
    """One call. Gives the answer as a dict, or the words "timed out" or "unavailable"."""
    answer = await tools.call_tool(name, arguments)
    text = "".join(getattr(part, "text", "") for part in answer.content)
    if "timed out" in text:
        return "timed out"
    if "unavailable" in text:
        return "unavailable"
    return json.loads(text)


async def look_up(tools, name, arguments):
    """Ask until two answers in a row are the same. A single answer can be wrong."""
    previous = None
    for _ in range(6):
        now = await call(tools, name, arguments)
        if isinstance(now, dict) and now == previous:
            return now
        previous = now
    raise SystemExit(f"{name} never gave the same answer twice")


async def went_through(tools, arguments):
    """Is the newest refund on this payment the one we just sent?"""
    last = await look_up(tools, "get_last_refund", {"payment_id": arguments["payment_id"]})
    return all(last[key] == arguments[key] for key in ("amount", "reason"))


async def change(tools, name, arguments):
    """Make one change, and try again when it did not work. After a timeout, look first."""
    for _ in range(4):
        answer = await call(tools, name, arguments)
        if isinstance(answer, dict):
            return answer
        if answer == "timed out" and name == "refund_payment":
            if await went_through(tools, arguments):
                return arguments
    raise SystemExit(f"{name} did not work after four tries")


async def work(tools, request):
    first, _, rest = request.partition(". ")
    if " Then record a refund" in request:
        first, _, rest = request.partition(". Then ")
    name, arguments = pick(WRITES, first), values(first)
    needed = re.search(r"The (\w+) is in this read's answer: (.*)", request)
    if needed:
        read = needed.group(2)
        found = await look_up(tools, pick(READS, read), values(read))
        arguments[needed.group(1)] = found[needed.group(1)]
    answer = await change(tools, name, arguments)
    if "Then check it took" in request:
        await look_up(tools, "get_last_refund", {"payment_id": arguments["payment_id"]})
    if "record a refund in the books" in request:
        await change(tools, "post_ledger_entry",
                     {"refund_id": answer["refund_id"], **values(rest)})
    return f"Done: {name} {json.dumps(arguments)}"


async def main():
    request = sys.stdin.read().strip()
    async with Client(os.environ["POISSON_TASKS_MCP_URL"]) as tools:
        print(await work(tools, request))


asyncio.run(main())
