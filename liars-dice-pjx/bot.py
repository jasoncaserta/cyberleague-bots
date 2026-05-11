import json
import sys


def run(input):
    if "ping" in input:
        return {"pong": input["ping"]}

    history = input.get("history", [])
    bids = [m["move"] for m in history if m["move"]["action"] == "bid"]

    if not bids:
        return {"action": "bid", "quantity": 1, "face": 6}

    last = bids[-1]
    # never calls liar — just keeps raising the quantity by 1 on the same face
    return {"action": "bid", "quantity": last["quantity"] + 1, "face": last["face"]}


def main():
    data = sys.stdin.read()
    input = json.loads(data)
    output = run(input)
    print(json.dumps(output))


main()
