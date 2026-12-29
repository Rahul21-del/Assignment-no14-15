Divisible = lambda No : No%3 == 0 and No%5==0

def main():
    Data = [16,15,18,52,25,45]
    print("input data : ", Data)

    FData = list(filter(Divisible, Data))

    print("Data after filter : ",FData)

if __name__ == "__main__":
    main()