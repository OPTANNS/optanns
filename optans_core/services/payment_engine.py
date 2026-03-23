def adjust_margin_for_payment(base_margin: float, payment_days: int):

    if payment_days <= 7:
        adjustment = 0.02

    elif payment_days <= 30:
        adjustment = 0.00

    elif payment_days <= 60:
        adjustment = -0.02

    else:
        adjustment = -0.04

    adjusted_margin = base_margin + adjustment

    return round(adjusted_margin, 4)