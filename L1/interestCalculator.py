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


def ruleaza():
    principal = citeste_pozitiv("Introduceți principalul: ")
    rata = citeste_pozitiv("Introduceți rata anuală a dobânzii (ex. 5, 6, 10): ")
    timp = citeste_pozitiv("Introduceți timpul în ani: ")

    dobanda = (principal * rata * timp) / 100
    print(f"Dobânda este: {dobanda}")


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
