def binary(no):
    num = 0
    place = 1

    while (no > 0):
        a = no % 2
        num = num + a * place
        place = place * 10
        no = no // 2

    return num


def main():

    a = int(input("Enter the number:"))

    ans = binary(a)

    print("Binary equivalent:", ans)


if __name__ == "__main__":
    main()