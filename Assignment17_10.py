def SumDigits(no):
    Sum = 0

    while no > 0:
        Digit = no % 10
        Sum = Sum + Digit
        no = no // 10

    return Sum


def main():
    Value = int(input("Enter Number: "))

    Ret = SumDigits(Value)

    print("Sum of Digits:", Ret)


if __name__ == "__main__":
    main()