def get_reseller_target_margin(quantity: int):

    if quantity >= 500:
        return 0.09

    elif quantity >= 250:
        return 0.11

    elif quantity >= 100:
        return 0.13

    else:
        return 0.15