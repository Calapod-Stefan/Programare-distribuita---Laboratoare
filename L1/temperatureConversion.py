def ruleaza():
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


def vrea_sa_continue(mesaj):
    while True:
        raspuns = input(mesaj).strip().lower()

        if raspuns in ("da", "d", "yes", "y"):
            return True
        if raspuns in ("nu", "n", "no"):
            return False

        print("Răspuns invalid! Scrieți \"da\" sau \"nu\".")


def main():
    while True:
        ruleaza()
        print()

        if not vrea_sa_continue("Doriți să continuați? (da/nu): "):
            print("La revedere!")
            break
        print()


if __name__ == "__main__":
    main()
