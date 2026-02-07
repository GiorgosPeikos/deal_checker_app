from .model import DealInputs, DealOutputs
from .fees import ebay_fee, round2

def evaluate_deal(inp: DealInputs) -> DealOutputs:
    g = inp.sell_price + inp.ship_charged
    fee = ebay_fee(g)

    profit = g - fee - inp.buy_price - inp.ship_cost - inp.packaging
    max_buy = g - fee - inp.ship_cost - inp.packaging - inp.target_profit
    decision = "BUY" if inp.buy_price <= max_buy else "SKIP"

    return DealOutputs(
        total_charged=round2(g),
        fee=fee,
        profit=round2(profit),
        max_buy=round2(max_buy),
        decision=decision,
    )
