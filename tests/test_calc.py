from dealchecker.core.model import DealInputs
from dealchecker.core.calc import evaluate_deal
from dealchecker.core.fees import ebay_fee

def test_fee_reference():
    assert ebay_fee(17.11) == 1.28

def test_evaluate_reference_case():
    inp = DealInputs(
        buy_price=3.0,
        sell_price=12.0,
        ship_charged=5.11,
        ship_cost=5.11,
        packaging=0.80,
        target_profit=5.0
    )
    out = evaluate_deal(inp)
    assert out.total_charged == 17.11
    assert out.fee == 1.28
    assert out.profit == 6.92
    assert out.max_buy == 4.92
    assert out.decision == "BUY"
