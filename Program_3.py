def generate_series_problem(a):
    if a % 2 == 0:
        a = a - 1
    
    result = []
    
    for i in range(a):
        odd_number = 2 * i + 1
        result.append(str(odd_number))
        
    print(", ".join(result))


if __name__ == "__main__":
        a = int(input("Enter integer a: "))
        generate_series_problem(a)