Squares = lambda No : (No * No)

def main():
    Data = [1,2,3,4,5,6]

    print("Input data : ", Data)

    FData = list(map(Squares, Data))

    print("Data after filter : ",FData)

if __name__ == "__main__":
    main()