  #addition section
def add():
    try:
        num_1=int(input("enter your 1st add number\n"))
        num_2=int(input("enter your 2nd add number\n"))
        total= num_1 + num_2
        print(f'total is {num_1}  {num_2} = {total}')
    except ValueError:
        print("Invalid input: please enter number only!!!")
        
    #subtraction section 
def sub():
    try:
        num_1=int(input("enter your 1st sub number\n"))
        num_2=int(input("enter your 2nd sub number\n"))
        total= num_1 - num_2
        print(f'total is {num_1}  {num_2} = {total}')
    except ValueError:
        print("Invalid input: please enter number only!!!")
       
    #multiplication section
def mul():
    try:
        num_1=int(input("enter your 1st mul number\n"))
        num_2=int(input("enter your 2nd mul number\n"))
        total= num_1 * num_2
        print(f'total is {num_1}  {num_2} = {total}')
    except ValueError:
        print("Invalid input: please enter number only!!!")
        
    #division section
def divd():
    try:
        num_1=int(input("enter your 1st divd number\n"))
        num_2=int(input("enter your 2nd divd number\n"))
        total= num_1 / num_2
        print(f'total is {num_1}  {num_2} = {total}')
    except ValueError:
        print("Invalid input: please enter number only!!!")
        exit()
        
def calculator():
        print("welcome to this calculator aspecet its works nice")
        operation = {
            "A" : ("addition" , add),
            "S" : ("Subtraction" , sub),
            "M" : ("Multiplication" , mul),
            "D" : ("Division" , divd)
        }
        
        while True:

            for i in operation:
                print(f"{i} - {operation[i][0]}")

            choose = input("Enter your choose from the above section\n").upper()
            if choose in operation:
                operation[choose][1]()
            else:
                print("invalid error")

            use_again = input("Will you like to use the calculator app again YES or NO________?\n").upper()
            try:
                if use_again == "YES":
                    calculator()
                elif use_again == "NO":
                    print("thanks for choosing us thanks")
                    break

                else:
                    print("kindly choose the right option")
            except ValueError:
                print("kindly choose the right option")

calculator()