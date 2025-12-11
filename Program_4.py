def count_multiples(input_list):
    result_dict = {}
    
    for i in range(1, 10):
        count = 0
        
        for num in input_list:
            if num % i == 0:
                count += 1
        
        result_dict[i] = count
        
    return result_dict


if __name__ == "__main__":
    input_numbers = [1, 2, 8, 9, 12, 46, 76, 82, 15, 20, 30]
    
    output = count_multiples(input_numbers)
    
    print(output)