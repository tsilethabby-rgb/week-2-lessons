# USD ($) to Rand (ZAR)

def convert_usd(amount, to_currency):
    to_currency = to_currency.upper()

    USD_TO_ZAR = 83.50   
    USD_TO_ZAR = 18.20   

    if to_currency == "ZAR":
        return amount * USD_TO_ZAR
    elif to_currency == "ZAR":
        return amount * USD_TO_ZAR
    else:
        print("Invalid currency. Use or 'ZAR'.")
        return None


def main():
    print("=== USD to Rupees Converter ===")

    amount = float(input("Enter amount in USD ($): "))
    to_curr = input("Convert to (ZAR): ")

    result = convert_usd(amount, to_curr)

    if result is not None:
        print(f"\n{amount:.2f} USD = {result:.2f} {to_curr.upper()}\n")


if __name__ == "__main__":
    main()

