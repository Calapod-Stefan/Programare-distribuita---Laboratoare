def ruleaza():
    while True:
        try:
            numar = int(input("Introduceți un număr întreg: "))
        except ValueError:
            print("Valoare invalidă! Introduceți un număr întreg.")
            continue
        break

    if numar % 2 == 0:
        print(f"{numar} este par.")
    else:
        print(f"{numar} este impar.")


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
