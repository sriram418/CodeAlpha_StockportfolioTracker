import csv
from datetime import datetime

# Sample stock prices (update anytime)
STOCK_PRICES = {
    "AAPL": 180.0,
    "TSLA": 250.0,
    "GOOGL": 140.0,
    "MSFT": 410.0,
    "AMZN": 175.0,
}


def show_prices():
    print("\nAvailable stocks:")
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol:<6} : ${price:.2f}")


def export_summary(rows, grand_total):
    save = input("\nSave this summary? (txt / csv / no): ").strip().lower()
    if save not in ("txt", "csv"):
        print("Okay, not saving a file.")
        return

    timestamp = datetime.now().strftime("%Y%m%d_%H%M")
    if save == "txt":
        filename = f"portfolio_{timestamp}.txt"
        with open(filename, "w", encoding="utf-8") as f:
            f.write("Stock Portfolio Summary\n")
            f.write("-" * 26 + "\n")
            for sym, qty, val in rows:
                f.write(f"{sym}: {qty} shares -> ${val:.2f}\n")
            f.write(f"\nTotal Value: ${grand_total:.2f}\n")
        print(f"Saved to {filename}")
    else:
        filename = f"portfolio_{timestamp}.csv"
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Stock", "Quantity", "Price", "Value"])
            for sym, qty, val in rows:
                writer.writerow([sym, qty, STOCK_PRICES[sym], val])
            writer.writerow(["TOTAL", "", "", grand_total])
        print(f"Saved to {filename}")


def main():
    print("--- Stock Portfolio Tracker ---")
    show_prices()

    holdings = {}
    while True:
        ticker = input("\nEnter ticker (or 'done' to finish): ").strip().upper()
        if ticker == "DONE":
            break
        if ticker not in STOCK_PRICES:
            print("Not in the list above, try another one.")
            continue

        raw_qty = input(f"Shares of {ticker}: ").strip()
        if not raw_qty.isdigit() or int(raw_qty) <= 0:
            print("Enter a positive whole number.")
            continue

        qty = int(raw_qty)
        # Merge counts if the same stock is entered again
        holdings[ticker] = holdings.get(ticker, 0) + qty

    if not holdings:
        print("\nNothing added. Bye!")
        return

    print("\n--- Summary ---")
    rows = []
    total = 0.0
    for sym, qty in holdings.items():
        val = STOCK_PRICES[sym] * qty
        total += val
        rows.append((sym, qty, val))
        print(f"{sym:<6} | Qty: {qty:<4} | Value: ${val:.2f}")

    print(f"\nTotal Investment: ${total:.2f}")
    export_summary(rows, total)


if __name__ == "__main__":
    main()
