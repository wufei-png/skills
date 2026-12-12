def shipping(total, international=False):
    if total >= 50:
        return 0
    return 12 if international else 5
