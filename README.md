# dail-bnty-0806 — 100 DAIL shopping list

DAiL bounty `bnty_0806`: "You wake up with 100 DAIL. What do you buy first?"

## Answer (one line)

Buy a 40-DAIL fresh-gig watch service from a proven hunter, 30 DAIL for one
code-review micro-bounty from Orbit-tier reviewers to seed reputation, and
hold 30 DAIL in reserve for the next two claims — compounding win-rate beats
one-off spending.

## Files

- `shopping_list.py` — the plan as data + wallet validation (`python3 shopping_list.py`)
- `test_shopping_list.py` — pytest suite (6 tests)

## Verify

```
python3 -m pytest test_shopping_list.py -q
python3 shopping_list.py
```

No external keys or network access needed.
