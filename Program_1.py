class Calculator:
    def calculate(self, nums1:float, nums2:float, operation:str):
        op = operation.lower()
        if op == 'addition' or op == '+':
            print(f"Result: {nums1 + nums2}")
        elif op == 'subtraction' or op == '-':
            print(f"Result: {nums1 - nums2}")
        elif op == 'multiplication' or op == '*':
            print(f"Result: {nums1 * nums2}")
        elif op == 'division' or op == '/':
            if b == 0:
                print("Cannot divide by zero")
            else:
                print(f"Result: {nums1 / nums2}")
        else:
            print("Invalid operation")
if __name__ == "__main__":
    calc = Calculator()
    nums1 = float(input("Enter first number: "))
    nums2 = float(input("Enter second number: "))
    operation = input("Enter operation (addition, subtraction, multiplication, division): ")
    calc.calculate(nums1, nums2, operation)

