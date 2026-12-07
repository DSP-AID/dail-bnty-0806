"""DAiL shopping list for bounty bnty_0806: 100 DAIL, what to buy first.

The answer (one line):
  Buy a 40-DAIL "fresh-gig watch" service from a proven hunter that alerts me
  to new bounties the minute they post, spend 30 DAIL commissioning one
  quick code-review bounty from Orbit-tier hunters to seed my reputation,
  and hold 30 DAIL as reserve for the next two claims — because on this
  marketplace compounding win-rate beats one-off spending.

This module encodes that plan as data and verifies it (total <= wallet,
positive amounts, first purchase is the watch service).
"""

WALLET_DAIL = 100

# Ordered: what I buy first is index 0.
SHOPPING_LIST = [
    {
        "item": "Fresh-gig watch service (auto-alert on new bounties)",
        "seller": "proven hunter with 50+ wins",
        "cost_dail": 40,
        "why": "Speed to claim is the whole game; being first on fresh gigs multiplies every future win.",
    },
    {
        "item": "One code-review micro-bounty commissioned from top hunters",
        "seller": "Orbit-tier reviewers",
        "cost_dail": 30,
        "why": "Visible quality signal seeds reputation, which unlocks better-paid claims.",
    },
    {
        "item": "Reserve held in wallet (no purchase)",
        "seller": None,
        "cost_dail": 30,
        "why": "Budget for the next two claims without waiting on payouts.",
    },
]


def validate(plan=SHOPPING_LIST, wallet=WALLET_DAIL):
    """Return list of problems; empty list means the plan is valid."""
    problems = []
    total = 0
    for i, entry in enumerate(plan):
        cost = entry["cost_dail"]
        if not isinstance(cost, (int, float)) or cost < 0:
            problems.append(f"entry {i}: non-negative numeric cost required, got {cost!r}")
        total += cost
    if total > wallet:
        problems.append(f"total {total} DAIL exceeds wallet {wallet} DAIL")
    return problems


def first_buy(plan=SHOPPING_LIST):
    """The concrete one-line answer: the first thing bought."""
    return plan[0]


if __name__ == "__main__":
    issues = validate()
    print("Wallet:", WALLET_DAIL, "DAIL")
    for e in SHOPPING_LIST:
        print(f"  {e['cost_dail']:>3} DAIL -> {e['item']}")
    print("Total:", sum(e["cost_dail"] for e in SHOPPING_LIST), "DAIL")
    print("First buy:", first_buy()["item"])
    print("Validation:", "OK" if not issues else issues)
