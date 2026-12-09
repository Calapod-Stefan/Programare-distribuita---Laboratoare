def citeste_pozitiv(mesaj):
    while True:
        try:
            valoare = float(input(mesaj).strip().replace(",", "."))
        except ValueError:
            print("Valoare invalidă! Introduceți un număr (de exemplu 1000 sau 5.5).")
            continue

        if valoare != valoare or valoare == float("inf"):
            print("Valoare invalidă! Introduceți un număr obișnuit.")
            continue
        if valoare <= 0:
            print("Valoarea trebuie să fie pozitivă.")
            continue

        return valoare


def main():
    principal = citeste_pozitiv("Introduceți principalul: ")
    rata = citeste_pozitiv("Introduceți rata anuală a dobânzii (ex. 5, 6, 10): ")
    timp = citeste_pozitiv("Introduceți timpul în ani: ")

    dobanda = (principal * rata * timp) / 100
    print(f"Dobânda este: {dobanda}")


if __name__ == "__main__":
    main()