def main():
    while True:
        try:
            scor = float(input("Introduceți scorul procentual (0-100): ").strip().replace(",", "."))
        except ValueError:
            print("Valoare invalidă! Introduceți un alt numar.")
            continue

        if scor != scor or scor < 0 or scor > 100:
            print("Scorul trebuie să fie între 0 și 100.")
            continue

        break

    if scor >= 90:
        print("Nota A")
    elif scor >= 80:
        print("Nota B")
    elif scor >= 70:
        print("Nota C")
    elif scor >= 60:
        print("Nota D")
    else:
        print("Nota F")


if __name__ == "__main__":
    main()

