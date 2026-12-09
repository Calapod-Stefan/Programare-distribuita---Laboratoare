def main():
    while True:
        try:
            celsius = float(input("Introduceți temperatura în grade Celsius: ").strip().replace(",", "."))
        except ValueError:
            print("Valoare invalidă! Introduceți un număr (de exemplu 25 sau -3.5).")
            continue

        if celsius != celsius or celsius in (float("inf"), float("-inf")):
            print("Valoare invalidă! Introduceți un număr obișnuit.")
            continue

        break

    fahrenheit = celsius * 9 / 5 + 32
    print(f"{celsius} grade Celsius = {fahrenheit} grade Fahrenheit")


if __name__ == "__main__":
    main()