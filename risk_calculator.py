"""Position-size and risk calculator for gold (XAU/USD) and Dow Jones (US30)."""

def position_size(balance, risk_percent, entry, stop_loss, contract_size=100):
    risk_amount = balance * risk_percent / 100
    distance = abs(entry - stop_loss)
    if distance == 0:
        raise ValueError("Entry and stop loss must differ")
    lots = risk_amount / (distance * contract_size)
    return round(lots, 2), round(risk_amount, 2)

if __name__ == "__main__":
    lots, risk = position_size(10000, 1, 2650.0, 2640.0)
    print(f"Gold example: lot size {lots}, risk ${risk}")
