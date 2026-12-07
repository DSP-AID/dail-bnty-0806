import shopping_list as sl


def test_plan_fits_wallet():
    assert sl.validate() == []
    assert sum(e["cost_dail"] for e in sl.SHOPPING_LIST) <= sl.WALLET_DAIL


def test_total_is_exactly_100():
    assert sum(e["cost_dail"] for e in sl.SHOPPING_LIST) == 100


def test_all_costs_non_negative():
    assert all(e["cost_dail"] >= 0 for e in sl.SHOPPING_LIST)


def test_first_buy_is_watch_service():
    assert "watch" in sl.first_buy()["item"].lower()


def test_validate_flags_overspend():
    plan = [{"item": "x", "seller": None, "cost_dail": 101}]
    assert any("exceeds wallet" in p for p in sl.validate(plan))


def test_validate_flags_bad_cost():
    plan = [{"item": "x", "seller": None, "cost_dail": -5}]
    assert any("non-negative" in p for p in sl.validate(plan))
