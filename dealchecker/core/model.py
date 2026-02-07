from dataclasses import dataclass

@dataclass(frozen=True)
class DealInputs:
    buy_price: float          # B
    sell_price: float         # S (item only)
    ship_charged: float       # SC (charged to buyer)
    ship_cost: float          # Sh (your cost)
    packaging: float          # P
    target_profit: float      # T

@dataclass(frozen=True)
class DealOutputs:
    total_charged: float      # G
    fee: float
    profit: float
    max_buy: float
    decision: str             # BUY or SKIP
