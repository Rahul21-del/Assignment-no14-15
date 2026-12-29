String = lambda No : len(No)>5

def main():
    Data = ["Monoj","Hemant","Rahul","Vishavraj"]

    print("Input data : ", Data)

    FData = list(filter(String, Data))

    print("Data after filter : ",FData)

if __name__ == "__main__":
    main()