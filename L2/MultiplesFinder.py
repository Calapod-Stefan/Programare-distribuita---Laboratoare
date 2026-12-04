def main():
    while True:
        try:
            x = int(input("Introduceți numărul x (pozitiv): "))
        except ValueError:
            print("Valoare invalidă! Introduceți un număr întreg.")
            continue
        if x <= 0:
            print("x trebuie să fie pozitiv.")
            continue
        break

    while True:
        try:
            y = int(input("Introduceți numărul y: "))
        except ValueError:
            print("Valoare invalidă! Introduceți un număr întreg.")
            continue
        break

    print(f"Multiplii lui {x} mai mici decât {y}:")
    for multiplu in range(x, y, x):
        print(multiplu)


if __name__ == "__main__":
    main()


