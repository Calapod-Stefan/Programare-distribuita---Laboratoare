import random
def main():
    numar_secret = random.randint(1, 20)
    incercari_maxime = 5

    print("Am ales un număr între 1 și 20. Ai 5 încercări să îl ghicești!")

    for incercare in range(1, incercari_maxime + 1):
        while True:
            try:
                ghicit = int(input(f"Încercarea {incercare}/{incercari_maxime}: "))
            except ValueError:
                print("Valoare invalidă! Introduceți un număr întreg.")
                continue
            if ghicit < 1 or ghicit > 20:
                print("Numărul trebuie să fie între 1 și 20.")
                continue
            break

        if ghicit == numar_secret:
            print("Corect!")
            break
        elif ghicit > numar_secret:
            print("Prea mare")
        else:
            print("Prea mic")
    else:
        print(f"Ai pierdut! Numărul era {numar_secret}.")


if __name__ == "__main__":
    main()