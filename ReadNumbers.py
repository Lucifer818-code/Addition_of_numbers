def read_number(count):
    numbers=[]
    for i in range(count):
        while True:
            try:
                values=int(input(f"Enter a Number {i+1}:"))
                numbers.append(values)
                break
            except ValueError:
                print("Invalid Input! Please Enter a Integer Value")
    return numbers