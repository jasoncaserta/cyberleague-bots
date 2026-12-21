import json
import sys
import math


def bid_prob(quantity, face, my_dice):
    """Probability that the total count of `face` across all 10 dice >= quantity.

    My dice are known. Opponent's 5 dice each match with prob 2/6 (face or wild 1).
    """
    my_count = my_dice.count(face) + (my_dice.count(1) if face != 1 else 0)
    needed = max(0, quantity - my_count)
    n, p = 5, 1 / 3
    return sum(math.comb(n, k) * p**k * (1 - p) ** (n - k) for k in range(needed, n + 1))


def strongest_face(my_dice):
    wilds = my_dice.count(1)
    return max(range(2, 7), key=lambda f: my_dice.count(f) + wilds)


def run(data):
    if "ping" in data:
        return {"pong": data["ping"]}

    my_dice = data["my-dice"]
    history = data.get("history", [])
    bids = [m["move"] for m in history if m["move"]["action"] == "bid"]

    if not bids:
        face = strongest_face(my_dice)
        qty = my_dice.count(face) + my_dice.count(1)
        return {"action": "bid", "quantity": max(1, qty), "face": face}

    last_qty = bids[-1]["quantity"]
    last_face = bids[-1]["face"]

    # Challenge if the current bid looks unlikely given our dice
    if bid_prob(last_qty, last_face, my_dice) < 0.25:
        return {"action": "liar"}

    # Build legal raises and pick the one most likely to be true
    candidates = []
    for face in range(last_face + 1, 7):
        candidates.append((last_qty, face))
    for qty in range(last_qty + 1, last_qty + 4):
        for face in range(2, 7):
            candidates.append((qty, face))

    best_qty, best_face_val = max(candidates, key=lambda c: bid_prob(c[0], c[1], my_dice))

    # If even our best raise looks shaky, challenge instead
    if bid_prob(best_qty, best_face_val, my_dice) < 0.35:
        return {"action": "liar"}

    return {"action": "bid", "quantity": best_qty, "face": best_face_val}


def main():
    data = sys.stdin.read()
    output = run(json.loads(data))
    print(json.dumps(output))


main()
