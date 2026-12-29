from functools import reduce

Product= lambda A,B : A*B

def main():
    Data = [1,2,3,4,5,6]

    print("Input data : ", Data)

    RData = reduce(Product, Data)

    print("Product:- ",RData)

if __name__ == "__main__":
    main()