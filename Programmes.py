#**********************************************************
# 🏆 Question 1
# Create a class Person with a private variable __name.
# Use set_name() to assign name
# Use get_name() to print name.
# Hint: Initialize with empty name first.
#**********************************************************

class Student:

    def __init__(self):
        self.__name=""

    def get_name(self):
        return self.__name

    def set_name(self,n):
        self.__name=n


S1= Student()
S1.set_name("JUNAID MUSTAFA JAMALI")
print(S1.get_name())            



#**********************************************************
# 🏆 Question 2
# Create a class Student with a private variable __marks.
# Setter should only accept marks between 0 and 100.
# If marks are invalid, print "Invalid marks!"
# Getter should return marks.
# Try with valid and invalid marks both. 
#**********************************************************
class Student:

    def __init__(self):
        self.__marks=None

    def get_marks(self):
        return self.__marks


    def set_marks(self,m):
        if m<0:
            print("INVALID MARKS")
        elif m >0 and m<=100:
            self.__marks=m
        else:
            print("INVALID MARKS ENTER MARKS BETWEEN (0 TO 100) :")          


s1 = Student()
s1.set_marks(20) 
print("------------------------------------------")
print("MARKS OF THE STUDENT IS : ",s1.get_marks())     
print("-------------------------------------------")  



#**********************************************************
# 🏆 Question 3
# Create a class Car with private variables:
# __brand
# __speed
# Write:
# set_speed() → don’t allow negative speed
# get_speed() → returns speed
#**********************************************************




class Car:
    def __init__(self):
        self.__brand="xyz"
        self.__speed=123


    def get_brand(self):
        return self.__brand
    
    def get_speed(self):
        return self.__speed
    
    def set_brand_name(self,b):
        self.__brand=b

    def set_speed(self,s):
        if s<0:
            print("-------------")
            print("INVLID SPEED")
            print("-------------")
        else:
            self.__speed=s


c1=Car()

c1.set_brand_name("Corolla")
print("---------------------------------------")
print("NAME OF THE BRAND IS : ",c1.get_brand())
print("---------------------------------------")

c1.set_speed(80)
print("Speed of the car is : ",c1.get_speed(),"km/h")
print("---------------------------------------")



#**********************************************************
# 🏆 Question 4
# Make a class Account:
# Private: __balance
# set_balance(amount) → don’t allow balance < 0
# get_balance() → returns balance
# Then print balance before and after updating.
#**********************************************************



class Account:

    def __init__(self):
        self.__balance=1000

    def initial_balance(self):
        return self.__balance
    
    def get_balance(self):
        return self.__balance
    
    def set_balance(self,b):
        if b<0:
            print("----------------")
            print("INVALID BALANCE")
            print("----------------")

        else:
            self.__balance=b


        


ac=Account()
print("-----------------------------------------------")
print("MY BALANCE BEFORE UPDATE IS : ",ac.initial_balance())
print("-----------------------------------------------")

ac.set_balance(150000)
print("MY BALANCE AFTER UPDATE : ",ac.get_balance())
print("-----------------------------------------------")



#**********************************************************
# 🏆 Question 5
# Make a class Rectangle:
# Private: __length, __width
# set_length() & set_width() → accept only positive numbers
# get_area() → return area (length × width)
# If invalid, print "Invalid dimensions!"
#**********************************************************



class Rectangle:

    def __init__(self):
        self.__length=4
        self.__width=4

    def get_area(self):
        return (self.__length*self.__width)
    
    def set_length(self,l):
        if l<0:
            print("-------------------------------")
            print(f"LENGTH MUST IS POSITIVE : {l}")
            print("-------------------------------")
        else:
            self.__length=l

    def set_width(self,w):
        if w <0:
            print("----------------------")
            print("WIDTH MUST BE POSITIVE") 
            print("----------------------")
        else:
            self.__width=w    


r1 = Rectangle()
# print(r1.get_area())        
r1.set_length(8)
r1.set_width(8)
print("-------------------------------")
print("TOTAL AREA IS : ",r1.get_area())
print("-------------------------------")


#**********************************************************
# 🏆 Question 6
# Ek Student class banao jisme private variable __grade ho.
# Grade A, B, C hi accept kare.
# Galat grade par error message print ho.
#**********************************************************


class Grade:
    def __init__(self):
        self.__input_grade='A'

    def get_grade(self):
        return self.__input_grade

    def set_grade(self,g):
        if g=='A' or  g=='B' or  g=='C':
            self.__input_grade=g
            print(f"YOU ENTERED CORRECT GRADE : {self.__input_grade}")
        else:
            self.__input_grade=g
            print("--------------")
            print("INVALID GRADE")    
            print("--------------")

check_grade = Grade()
check_grade.set_grade('A')
print(check_grade.get_grade())



#===========================================================
# 🏆 Question 6
# Ek BankAccount class banao jisme private variable __pin ho.
# Getter sirf “****” return kare (pin hide kare).
# Setter se new pin tabhi set ho jab pin 4 digits ka ho.
#===========================================================


class Password:

    def __init__(self):
        self.__pin='1234'
        self.__masked_pin='*'*len(self.__pin)

    def get_pin(self):
        return self.__masked_pin   


    def set_password(self,p):
        if len(p)>=4:
            self.__masked_pin='*'*len(p)
            print("="*30)
            print("YOUR PASSWORD HAS BEEN UPDATED : ")   
            print("="*30) 
        else:
            print("="*40)
            print(f"THERE IS NO NEED OF ANY UPDATING YOU PIN : ") 
            print("="*40)   


ob=Password()
# print(ob.get_pin())  
ob.set_password('12345678')
# ob.set_password("12")
print(ob.get_pin())  


#=======================================================
# 🏆 Question 7
# Ek Laptop class banao jisme private variable __ram ho.
# RAM sirf “8GB”, “16GB”, “32GB” me se ho.
# Galat value par error show ho.
#=======================================================


class Laptop:

    def __init__(self):
        self.__ram='8GB'


    def get_ram(self):
        return self.__ram


    def set_ram(self,r):
        if r in ('8GB','16GB','32GB'):
            print("*"*30)
            print("GB IS CORRECT : ")   
            print("*"*30)

        else:
            self.__ram=r
            print("*"*20)
            print("WRONG VALUE FOR GB : ")
            print("*"*20)



gb= input("ENTER THE GB : ")
ob=Laptop()
print(ob.get_ram())
ob.set_ram('66')
print(ob.get_ram())

