from ReadNumbers import*
from partialsum import*
from calculate import*

def main():
    try:
        count=int(input("Enter How Many Values Genrate?:"))
        if count <=0:
            print("Count Must Be Greater Then 0!")
            return 
        
        numbers=read_number(count)
        total=calculate_sum(numbers)

        print(f"\nAddition Of Numbers is :{total}")
    except ValueError:
        print("Invalid Input for Count! Please Enter a Valid Integer.")
    except KeyboardInterrupt:
        print("\nProgram Interupted By User.")
main()