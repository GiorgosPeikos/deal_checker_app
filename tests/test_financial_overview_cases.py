import pytest

from dealchecker.core.calc import evaluate_deal
from dealchecker.core.model import DealInputs


CASES = [
    # name, B,     S,     SC,    Sh,   P,    fee_exp, profit_exp, total_cost_exp, G_exp
    # total_cost_exp here means Excel "Total Cost" = Shipping + Transactional Fees + Packaging (excludes buy price B)
    ("Smurf - Haystack", 3.00,  6.89, 5.11, 5.11, 0.60, 1.01,  2.28,  6.72, 12.00),
    ("Smurf - Jogger",   3.00,  8.89, 5.11, 5.11, 0.60, 1.11,  4.18,  6.82, 14.00),
    ("Smurf - Rugby #1", 3.00, 16.89, 5.11, 5.11, 0.60, 1.55, 11.74,  7.26, 22.00),
    ("Smurf - Rugby #2", 3.00, 16.89, 5.11, 5.11, 0.60, 1.55, 11.74,  7.26, 22.00),
    ("Spoons",           5.00, 19.89, 5.11, 5.11, 0.60, 1.71, 12.58,  7.42, 25.00),
    ("Smurf a gram - Chef", 2.00, 39.89, 5.11, 5.11, 0.60, 2.80, 34.49,  8.51, 45.00),

    ("Gormiti - Xiron",                 0.85,  7.89, 5.11, 5.11, 0.60, 1.06,  5.38,  6.77, 13.00),
    ("Gormiti - Forgius Martello Di Fuoco", 0.85, 3.89, 5.11, 5.11, 0.60, 0.84, 1.60, 6.55,  9.00),
    ("Gormiti - L'Antico Thorg",        0.85,  4.89, 5.11, 5.11, 0.60, 0.90,  2.54,  6.61, 10.00),
    ("Gormiti - Signore Della Foresta", 0.85,  3.89, 5.11, 5.11, 0.60, 0.84,  1.60,  6.55,  9.00),
    ("Gormiti - Delos, il Conte dei Mari", 0.85, 3.89, 5.11, 5.11, 0.60, 0.84,  1.60,  6.55,  9.00),
    ("Gormiti - Grankios il Vendicatore", 0.85, 2.39, 5.11, 5.11, 0.60, 0.76,  0.18,  6.47,  7.50),
    ("Gormiti - Rospalude la Forzuta",  0.85,  3.89, 5.11, 5.11, 0.60, 0.84,  1.60,  6.55,  9.00),
    ("Gormiti - Trematerra",            0.85,  2.89, 5.11, 5.11, 0.60, 0.79,  0.65,  6.50,  8.00),
    ("Gormiti - Sporius",               0.85,  2.39, 5.11, 5.11, 0.60, 0.76,  0.18,  6.47,  7.50),
    ("Gormiti - Gorbattente dei Venti", 0.85,  2.39, 5.11, 5.11, 0.60, 0.76,  0.18,  6.47,  7.50),

    ("Clash Of Heroes - Abyssal Lord Inferno", 0.85, 6.89, 5.11, 5.11, 0.60, 1.01, 4.43, 6.72, 12.00),
    ("Huntik Secrets & Seekers - Vigilante", 0.85, 11.00, 5.00, 5.11, 0.60, 1.22, 8.22, 6.93, 16.00),
    ("EFSI – Ford T 1919",                 1.00,  4.50, 5.00, 5.11, 0.60, 0.87, 1.92, 6.58,  9.50),

    ("Tele System - DVD Player - TS5200 VXB", 0.00, 22.00, 5.00, 5.22, 0.00, 1.82, 19.96, 7.04, 27.00),
    ("Ricevitore HD TV Digitale - ODS 2000H", 0.00, 25.00, 5.00, 5.22, 0.00, 1.98, 22.80, 7.20, 30.00),
    ("Ricevitore Clarke-Tech - C-Tech 2100",  0.00, 19.95, 0.00, 5.22, 0.00, 1.44, 13.29, 6.66, 19.95),

    ("McFarlane ONIMUSHA 2 - GOGANDANTES Capcom 2002", 18.18, 35.00, 5.00, 5.11, 0.00, 2.52, 14.19, 7.63, 40.00),
    ("WWE WWF Wrestlemania 1 And 2 DVD", 2.00, 45.00, 0.00, 5.11, 0.60, 2.80, 34.49, 8.51, 45.00),

    ("GORMITI - IL SIGNORE DELLA FORESTA - SORPRESA UOVO DI PASQUA", 1.00, 4.00, 5.00, 5.11, 0.60, 0.84, 1.45, 6.55,  9.00),
    ("Corazziere Francese", 4.00, 8.00, 5.00, 5.11, 0.60, 1.06, 2.23, 6.77, 13.00),
    ("Cartoon - Arrivano i pompieri - Walt Disney Film", 2.00, 15.00, 5.00, 5.11, 0.60, 1.44, 10.85, 7.15, 20.00),
]


def r2(x: float) -> float:
    return round(float(x), 2)


@pytest.mark.parametrize(
    "name,B,S,SC,Sh,P,fee_exp,profit_exp,total_cost_exp,G_exp",
    CASES
)
def test_matches_financial_overview(name, B, S, SC, Sh, P, fee_exp, profit_exp, total_cost_exp, G_exp):
    out = evaluate_deal(
        DealInputs(
            buy_price=B,
            sell_price=S,
            ship_charged=SC,
            ship_cost=Sh,
            packaging=P,
            target_profit=5.0,
        )
    )

    # Core: matches Excel
    assert r2(out.fee) == r2(fee_exp), f"{name}: fee"
    assert r2(out.profit) == r2(profit_exp), f"{name}: profit"

    # Excel gross: Total Listed (inc. shipping)
    gross = S + SC
    assert r2(gross) == r2(G_exp), f"{name}: gross (S+SC)"

    # Excel "Total Cost" (red): Shipping + Transactional Fees + Packaging (excludes buy price)
    excel_total_cost = Sh + out.fee + P
    assert r2(excel_total_cost) == r2(total_cost_exp), f"{name}: total_cost (Sh+Fee+P)"
