def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9


def main():
    print("=== Fahrenheit to Celsius Converter ===")
    
    f = float(input("Enter temperature in Fahrenheit: "))
    c = fahrenheit_to_celsius(f)
    
    print(f"{f}°F = {c:.2f}°C")


if __name__ == "__main__":
    main()
