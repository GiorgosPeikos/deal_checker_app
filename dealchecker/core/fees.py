def round2(x: float) -> float:
    return round(x + 1e-9, 2)

def ebay_fee(total_charged: float) -> float:
    """
    Fee = ROUND(((G*0.04098361)+(G*0.0035)+0.29)*1.22,2)
    """
    g = total_charged
    fee = ((g * 0.04098361) + (g * 0.0035) + 0.29) * 1.22
    return round2(fee)
