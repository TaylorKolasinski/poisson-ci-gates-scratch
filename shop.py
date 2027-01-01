"""The order system behind the desk's tools: a small one in memory, or an MCP server when `url` is set."""
import json
import random
import urllib.request

url = None                          # the MCP server's address; None is the shop in memory
headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
orders, trouble = {}, None          # the shop in memory, and the draw that makes its calls time out


def start(seed=0, share=0.0):
    """A clean shop. `share` of its calls time out, drawn from `seed`."""
    global orders, trouble
    orders = {name: {"id": name, "order_id": name} for name in
              ("A-3317", "A-3318", "A-3319", "A-3320", "A-3321", "A-3322")}
    draw = random.Random(seed)
    trouble = lambda: draw.random() < share


def send(tool, **sent):
    if url:
        return over_mcp(tool, sent)
    if trouble():
        raise TimeoutError("the order system did not answer")
    order = orders[sent["order_id"]]
    if tool != "get_order":
        order.update(sent)
    return dict(order)


def over_mcp(tool, sent):
    if "Mcp-Session-Id" not in headers:
        post("initialize", protocolVersion="2025-06-18", capabilities={}, clientInfo={"name": "desk", "version": "1"})
        post("notifications/initialized")
    result = post("tools/call", name=tool, arguments=sent)["result"]
    order = json.loads(result["content"][0]["text"])
    if result.get("isError") or "error" in order:
        raise RuntimeError(f"the order system refused {tool}: {order}")
    return order


def post(method, **params):
    message = {"jsonrpc": "2.0", "method": method, "params": params}
    if not method.startswith("notifications/"):
        message["id"] = 1
    ask = urllib.request.Request(url, json.dumps(message).encode(), headers)
    with urllib.request.build_opener(urllib.request.ProxyHandler({})).open(ask, timeout=60) as reply:
        headers["Mcp-Session-Id"] = reply.headers.get("Mcp-Session-Id") or headers.get("Mcp-Session-Id", "")
        text = reply.read().decode()
    lines = [line[5:] for line in text.splitlines() if line.startswith("data:")] or [text]
    return json.loads(lines[-1]) if "id" in message else None
