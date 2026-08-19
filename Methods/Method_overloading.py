#implicit method overloading
#Having multiple methods with the same name but different parameters, so the method can work with different numbers/types of arguments
class calculator:
    def add(self,a,b,c =0):
        return a+b+c

cal = calculator()
print(cal.add(2,3))      # 5    
print(cal.add(2,3,4))    # 9 having multiple methods with the same name but different parameters, so the method can work with different numbers/types of arguments
 #PYTHON DOES NOT ALLOW EXPLICIT METHOAD OVERLOADING BECAUSE IT DOES NOT SUPPORT FUNCTION OVERLOADING. IF WE DEFINE A METHOD WITH THE SAME NAME, THEN THE LATEST DEFINITION WILL OVERRIDE THE PREVIOUS ONE.