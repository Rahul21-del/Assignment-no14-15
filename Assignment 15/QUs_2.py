Even = lambda No : (No % 2 == 0)

def main():
    Data = [1,2,3,8,6,5,7]

    print("Input data : ", Data)

    FData = list(filter(Even, Data))

    print("Data after filter : ",FData)

if __name__ == "__main__":
    main()