Value1 = input("Value\n")
Value2 = input("Value\n")
Operator = input("Choose an operation +, -, *, /\n")
value1 = int(Value1)
value2 = int(Value2)
if Operator =="*" :
    Solution = value1 * value2
    print("Your solution is =",Solution)
elif Operator =="+" :
    Solution = value1 + value2
    print("Your solution is =",Solution)
elif Operator =="/" :
    Solution = value1 / value2
    Solution = float(Solution)
    print("Your solution is =",Solution)            
elif Operator =="-":
    Solution = value1 - value2  
    print("Your solution is =",Solution)
else:    print("Invalid operator")     
