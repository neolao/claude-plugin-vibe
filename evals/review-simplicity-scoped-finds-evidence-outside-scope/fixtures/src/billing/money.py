def format_money(amount, symbol_first):
    if symbol_first:
        return f"EUR {amount:.2f}"
    return f"{amount:.2f} EUR"
