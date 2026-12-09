def main():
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


if __name__ == "__main__":
    main()