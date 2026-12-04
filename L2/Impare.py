def main():
    while True:
        try:
            n = int(input("Introduceți numărul n (minim 1): "))
        except ValueError:
            print("Valoare invalidă! Introduceți un număr întreg.")
            continue
        if n < 1:
            print("n trebuie să fie cel puțin 1.")
            continue
        break

    print(f"Numerele impare până la {n}:")
    for numar in range(1, n + 1, 2):
        print(numar)


if __name__ == "__main__":
    main()

