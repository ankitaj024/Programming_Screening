def generate_series(n):
    if n<1:
        print("Print enter positive integer")
        return
    
    result = []

    for i in range(1, n+1):
        odd_number = (2 * i) - 1
        result.append(str(odd_number))

    print(", ".join(result))

if __name__ == "__main__":
    n = int(input("Enter the value of n: "))
    generate_series(n)
