import sys 

def power_calculate(base,exponent):
    return base**exponent
"if__name__" == "__main__"
    
print("===Power Calculation===")
    
try:
       if len(sys.argv)==3:
            base=int(sys.argv[1])
            exponent=int(sys.argv[2])
       else:
            base=int(input("Enter base:"))
            exponent=int(input("Enter exponent:"))
       
       print("Result:",power_calculate(base,exponent))
        
except ValueError:
    print("Invalid input")
    