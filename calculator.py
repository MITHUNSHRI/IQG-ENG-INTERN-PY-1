from datetime import datetime, timedelta


def get_positive_float(prompt_text):
    while True:
        raw = input(prompt_text).strip()
        try:
            value = float(raw)
            if value <= 0:
                print("Error: Please enter a positive number greater than 0.")
                continue
            return value
        except ValueError:
            print("Error: Invalid number. Please enter a valid numeric amount.")


def get_positive_int(prompt_text):
    while True:
        raw = input(prompt_text).strip()
        try:
            value = int(raw)
            if value <= 0:
                print("Error: Days must be a positive whole number greater than 0.")
                continue
            return value
        except ValueError:
            print("Error: Invalid integer. Please enter a valid whole number.")


def get_start_date(prompt_text):
    while True:
        raw = input(prompt_text).strip()
        try:
            return datetime.strptime(raw, "%d/%m/%Y")
        except ValueError:
            print("Error: Invalid date. Please enter the date in dd/mm/yyyy format (e.g., 02/12/2026).")


def collect_inputs():
    while True:
        name = input("Name: ").strip()
        if name:
            break
        print("Error: Name cannot be empty.")

    card_balance = get_positive_float("Card: ")
    wallet_cash = get_positive_float("Wallet: ")
    meal_cost = get_positive_float("Meals: ")
    travel_cost = get_positive_float("Travel: ")
    days = get_positive_int("Days: ")
    start_date = get_start_date("Start date (dd/mm/yyyy): ")

    return {
        "name": name,
        "card_balance": card_balance,
        "wallet_cash": wallet_cash,
        "meal_cost": meal_cost,
        "travel_cost": travel_cost,
        "days": days,
        "start_date": start_date,
    }


def calculate_commute_summary(inputs):
    days = inputs["days"]
    total_card_spend = inputs["travel_cost"] * days
    total_wallet_spend = inputs["meal_cost"] * days

    remaining_card = inputs["card_balance"] - total_card_spend
    remaining_wallet = inputs["wallet_cash"] - total_wallet_spend

    card_shortfall = max(0.0, total_card_spend - inputs["card_balance"])
    wallet_shortfall = max(0.0, total_wallet_spend - inputs["wallet_cash"])

    end_date = inputs["start_date"] + timedelta(days=days - 1)

    return {
        "total_card_spend": total_card_spend,
        "total_wallet_spend": total_wallet_spend,
        "remaining_card": remaining_card,
        "remaining_wallet": remaining_wallet,
        "card_shortfall": card_shortfall,
        "wallet_shortfall": wallet_shortfall,
        "start_date_str": inputs["start_date"].strftime("%d/%m/%Y"),
        "end_date_str": end_date.strftime("%d/%m/%Y"),
    }


def display_summary(inputs, summary):
    print("\n--- Office Commute & Expense Summary ---")
    print(f"Name              : {inputs['name']}")
    print(f"Working Days      : {inputs['days']} ({summary['start_date_str']} to {summary['end_date_str']})")
    print(f"Daily Travel Cost : {inputs['travel_cost']:.2f} (Card)")
    print(f"Daily Meal Cost   : {inputs['meal_cost']:.2f} (Wallet)")
    print(f"Total Card Spend  : {summary['total_card_spend']:.2f}")
    print(f"Total Wallet Spend: {summary['total_wallet_spend']:.2f}")
    print(f"Remaining Card    : {summary['remaining_card']:.2f}")
    print(f"Remaining Wallet  : {summary['remaining_wallet']:.2f}")

    if summary["card_shortfall"] == 0 and summary["wallet_shortfall"] == 0:
        print("Status            : Sufficient funds on both Card and Wallet.")
    else:
        if summary["card_shortfall"] > 0:
            print(f"Shortfall Warning : Card balance is short by {summary['card_shortfall']:.2f}.")
        if summary["wallet_shortfall"] > 0:
            print(f"Shortfall Warning : Wallet cash is short by {summary['wallet_shortfall']:.2f}.")


def main():
    inputs = collect_inputs()
    summary = calculate_commute_summary(inputs)
    display_summary(inputs, summary)


if __name__ == "__main__":
    main()
