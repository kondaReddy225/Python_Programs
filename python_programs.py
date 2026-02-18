#write a pp to find n th fibonacii number?
#step1:-continuosly genarete the fibonaci number
#step2:-to check given number is even or not
#step3:-if ggiven number is even count wii be increment
#step4:- campare the count is equal to n th number
#fibonacii numbers star with 0 1 1 2 3 4 5 6 7.......
'''num=int(input('enter a n number:'))
count=0
a=0
b=1
while True:
    c=a+b
    if c%2==0:
        count=count+1
    if count==num:
        print(c)
        break
    a=b
    b=c'''
    
#SAME CODE BUT SMALL CHANGE
'''num=int(input('enter a n number:'))
count=0
a=0
b=1
while True:
    c=a+b
    if c%2==0 and count==2:
        count=count+1
        count==num
        print(c)
        break
    a=b
    b=c'''
#KEY WORD "CONTINUE" Is use to skip present iterasition and move to next itarstion....
#example program:-
'''i=0
while i<=5:
    i=i+1
    print('itareataion started',i)
    if i%2==0:
        continue
    print('itareation ended',i)'''
#same but small change
'''i=0
while i<5:
    print('iteration started',i)
    if i%2==0:
          continue
    print('iteration ended ',i)
    i=i+1'''
#BY USING BREAK AND CONTINUE
'''ENTER A CHaracter :z
enter charectare is Z

ENTER A CHARACTER: C:-------continue
enter a character is c

ENTER A CHARACTER:Y
enter a character is Y

ENTER A CHARACTER :b:-----------break
enter a character is B
while True:
    ch = input('enter a charector:')
    if "c" or "C":
        continue
    if "b" or "B":
        break
    print('enter acharacter is',ch)'''
#----------------------------------------------------------------------------------------------------
#21/03/2025    :-PERFECT NUMBER 
#--------------
#WRITE A PP GIVEN NUMBER IS PERFECT NUMBER OR NOT?
'''num=int(input('enter a number:'))
divisor=1
sum1=0
while divisor<=num//2:
    if num%divisor==0:
        sum1+=divisor
    divisor+=1
if sum1==num:
    print('perfect number is',num)
else:
    print('not perfect number',num)'''

#______________________________________________________________________________
#write a python program to print 1 to 100 perfect numbers?
'''start=int(input('enter a start number:'))
end=int(input('enter a ending number:'))
while start<=end:
    divisor=1
    sum1=0
    while divisor<=end//2:
        if start%divisor==0:
            sum1+=divisor
        divisor+=1    
    if sum1==end:
        print('start',start)
    start+=1  '''       
#______________________________________________________________________________________            
#pattens
 #write a pattens to print below pattens given num is 5?
'''*
**
***
****
*****
rows=int(input('enter a number of rows:'))
k=1
while k<=rows:
    print('*'*k)
    k+=1'''
#write a pp to print bbelow patten based on given number?
'''     *
    **
   ***
  ****
 *****
******
rows=int(input('enter a number rows:'))
s=1
space=' '
star='*'
while s<=rows:
    print(space*(rows-s),'*'*s)
    s+=1'''
#____________________________________________________
'''*****
****
***
**
*
rows=int(input('enter a number of rows:'))
k=0
while k<=rows:
    print('*'*(k-rows))
    k+=1'''
#----------------------------------------------------
'''
*****
 ****
  ***
   **
    *
rows=int(input('enter a number of rows:'))
k=0
space=' '
while k<=rows:
    print(space*k,end='')
    print('*'*(rows-k))
    k+=1'''
#---------------------------------
'''
     *
    ***
   *****
  *******
 ********* 
rows=int(input('enter a number of rows:'))
s=1
while s<=rows:
    print(' '*(rows-s),'*'*(2*s-1))
    s+=1'''

#reverse of the above pattern
'''rows=int(input('enter a number of rows:'))
s=1
while s<=rows:
    print(' '*(s-1),'*'*(2*5-2*s+1))
    s+=1'''

#fruite pp?
'''print('*'*10,'fruite shop','*'*10)

print('Apple')
print('Banna')
print('Mango')
print('Grapes')
print('Orange')
print()
cart=[]
while True:
    print('1.add')
    print('2.remove')
    print('3.view')
    print('4.Exit')
    
    ch=int(input('choose one option:'))
    if ch==1:
        fruit=('which fruit? ')
        if fruit in cart:
            print(fruit,'fruit is alredy is available')
        else:
            cart.append(fruit)
            print(fruit,'is added to cart')
    elif ch==2:
        fruit=('which fruite')
        if fruit in cart:
            cart.remove(fruit)
            print(fruit,' is remove from cart')
        else:
            print(fruit,'is not available')
    elif ch == 3:
        for f in cart:
            print(f,end='')
            print()
            print('*'*26)
    elif ch==4:
         break
    else:
        print('choose one option:')'''

#write a pp sum of natural numbers?
''''sum1=0
for i in range(1,11):
    sum1+=i
print(sum1)'''
#write a pp sum of prime numbers?
'''n=int(input('enter a number:'))#5
i=1
s=0
while i<=n:
    s=s+i
    i=i+1
print(s)'''
#write a pp sum of the divisors gievn numbers?
'''num=int(input('enter a number:'))
s=0
d=1
while d<=num:
    if num%d==0:
        print(d)
    d=d+1'''
#write pp given number is prime or not?
'''num=int(input('enter a number :'))
d=1
count=0
while d<=num:
    if num%2==0:
        count+=1
    d=d+1
if count==num:
    print('prime')
else:
    print('not prime')'''
#advance level prime or not?
'''num=int(input('enter a number:'))
if num%2==0:
    print('not a prime number')
else:
    d=2
    count=0
    while d<=num//2:
        if num%2==0:
            count+=1
        d=d+1
        if count==0:
            print('prime')
        else:
            print('not prime')'''
#write a pp 1 to 100 prime numbers?
'''start=int(input('enter a first:'))
end=int(input('enter a second:'))
while start<=end:
    d=1
    count=0
    while d<start:
        if start%d==0:
            count+=1
    d+=1   
    if count==2:
        print(start)
    start=start+1 '''      
#sum of the given digits?
'''n=int(input('enter a number:'))
s=0
while n>0:
    k=n%10
    s=s+k
    n=n//10
    break
print(s)'''
#sum of the digits using while loop?
'''n=int(input('enter a number:'))
s=0
while n>0:
    k=n%10
    s=s+k
    n=n//10
    print(s)'''
#first 100 prime numbers?
#fix=int(input('enter a fix number:'))
'''num=int(input('enter a number:'))
count=0
while count<100:
    d=2
    while d<num//2:
        if num%d==0:
            count=count+1
    d+=1
    if count==num:
        print(num)'''
#-------26/03/2025---------------
#write a reverse of reverse of the given number?
'''num=int(input('enter a number:'))
sum1=0
reverse=0
while num>0:
    s=num%10
    sum1=sum1+s
    reverse=reverse*10+s
    num=num//10
print(sum1)'''


#write a pp to print given below pattens?
'''
1
12
123
1234
1235
rows=int(input('enter a number of rows:'))
i=1
while i<=rows:
    j=1
    while j<=i:
        print(j,end='')
        j+=1
    print()
    i+=1
'''
#write a pp to print this patten ?
'''
A
AB
ABC
ABCD
ABCDE
rows=int(input('enter a number of rows:'))
i=1
while i<=rows:
    j=1
    while j<=i:
        print(chr(64+j),end='')
        j+=1
    print()
    i+=1'''
    
#write a pp to print patten?
'''
rows=int(input('enter a number:'))
i=1
while i<=rows:
    print(' '*(rows-i),end='')
    j=1
    while j>=1:
        print(chr(64+j),end='')
        j=j-1
    print()
    i+=1'''
#*************************************
#write a python program to find missing number in a list?
'''
x=[1,3,4,5,6]
s=1
for i in x:
    res=i+s
    if res==2:
        print(res)'''
#write a pp merge two lists in python with out using bulit in methods such as oppend ,extend or +operator?
#write a pp to find highest and smallet number in a list?
'''
x=[10,20,30,40,50]
maximum=float('-inf')
minimum=float('inf')
for i in x:
    if i>maximum:
        maximum=i
for i in x:
    if i<minimum:
        minimum=i
print(maximum)
print(minimum)
'''

#*******************04/04/2025*******************
#shallow copy and deep copy
'''
x=[1,2,3,4]
print(id(x))
print(id(0))
print(id(1))
print(id(2))
print(id(3))'''
#write a pp 1 to 100 alterante primary number?
'''count=0
for i in range(2,(100//2)+1):
    #print(i)
    if i%2==0:
        count+=i
        
else:
    #count+=1
    if count==2:
        print(i)
    '''
#write a pp sum of the even elements place in a given list?
'''n=[1,2,3,4,5,6,7,8,9]
s=0
for i in range(0,len(n)):
    if i%2==1:
        s+=i
        print(s)'''

#in tuple questtion mutable r not?
#no
'''
x=[1,2,3,4]
print(id(x))
#li=list(x)
x.append(200)
#x=tuple(li)
print(id(x))
print(x)
'''

#sum of all elements in a list?
'''
n=[2,4,5,6]
s=0
for i in n:
    s+=i
print(s)'''
#write rverse of the given list?
'''
x=[1,2,3,4,6]
y=[]
for i in x:
    y=[i]+y
print(y)

# or   
x=[1,2,3,4,6]
#y=[]
x.reverse()

'''
#lambda function
#lambda function is used to not modifies regular function
#it is small
# execute within calling
#examples of lambda function
#squares of the program
#s=lambda a:a**2
#print(s)
                 #14/05/2025 functions
#proceduere oreinted program
#it is reusable and no:of people works on same task
#code will be simplefy
#diffetrent perameters:- they are 5types position arguments ,list of arguments ,keyword aerguments,defsult ,dictinory arguments...
#perfect number in functions?
'''
sum of divisors is equal to given number is perfect number?
def isperfect(num):
    s=0
    d=1
    while d<=num//2:
        if d%num==0:
            s+=d
        d+=1
    if num==s:
        return True

    else:
        return False
def main():    
    res=isperfect(8)
    print(res)
    res=isperfect(6)
    print(res)
main()
'''

#write pp to print 1 to 1000 even numbers using only functions?
'''
def evennumbers(s,e):
    output=[]
    for i in range(s,e+1):
        if i%2==0:
            output.append(i)
    return output
res=evennumbers(1,100)
print(res)
'''

            #generator
#generator is a special function fuction return yield keyword whith in the function
#eaxmple program:-
'''
def genexp():
    print('firts value')
    yield 10
    print('second value')
    yield  20
    print('third value')
    yield 30
for i in genexp():
    print(i)
  
        
'''
#even numbers pp by using yield key word?
'''
def evennumbers(s,e):
    for i in range(s,e+1):
        if i%2==0:  
            yield i
for i in evennumbers(1,100):
    print(i)
'''

                     #16/05/2025
#SCOPE:--- availablety of variable within program is nothing but scope..
#scopes are four types:-- Global,local,non loacal(or)enclosing,Builtin scope..
#global---variable is defined out side of a function and which is used in anywhere in program ...

#ex:--
'''x=10
def display():
    print(x)
   
display()
print(x)
        
    '''
#recursive function
#A recursive function in Python is defined like any other function, but it includes a call to itself within its definition.
#we don't know how many loops are use that case use recurseve function
#write  a pp fletten given list?
'''
x=[1,2,[3,4],[5,6,7],8,9,10,[11,12],20,40]
output=[]
def flatten(y):
    for i in y:
        if type(i)==list:
          flatten(i)
        else:
            output.append(i)
            
flatten(x)
print(output)
'''
#input 5 output=54321012345
'''
def display(n):
    print(n,end='')
    if n==0:
        return
    display(n-1)
    print(n,end='')

display(5)    
'''
#binary search by using recursion function?
'''

x=[10,5,3,6,7,4]
x.sort()
#print(x)
def binary(x,y=5,s=1,e=len(x)-1):
    middle=(s+e)//2
    if s>e:
        print('element is not found')
    
    elif x[middle]==y:
        print('elememt if found')
    elif x[middle]>y:
        return binary(x,y,x[middle]-1,e)
    elif x[middle]<y:
        return binary(x,y,x[middle]+1,e)
    else:
        pass

res=binary(x)
print(res)
'''






  
 
                     #27/05/2025 iterator


#In Python, an iterator is an object that allows you to traverse through all the elements of a collection (like a list, tuple, or string) one element at a time.
#An iterator is created using iter().

#You get items one at a time using next().

#When it's done, it stops (with an error called StopIteration). by using the iterator object use elements any where in the program..
#it will be remenber already read element in execution of program..
'''
x=[1,2,'jkr','sou','anu']
it=iter(x)
print(next(it))
print(next(it))
x.clear()
print(next(it))
'''
      #ENUMERATOR
#enumerate() gives you both the index  and the value when looping through a collection.
#enumerate() works on any iterable (like list, tuple, string).

#You get (index, item) in each loop.

#You can even change the starting index #it gives sequences when loop is iterable..
'''
x=[1,2,'jkr','sou','anu']
for i in enumerate(x ,start=4):
    print(i)
'''

#oops(object oriented program)
'''
 OOPs (Object-Oriented Programming System) in Python is a programming paradigm that uses objects and classes
 to design and organize code. Python supports OOPs fully, making it easier to structure complex programs and reuse code.

🔹 Key Concepts of OOP in Python:
Class: Blueprint for creating objects.

Object: Instance of a class containing data and functionality.

Encapsulation: Hiding internal data and exposing only what is necessary.

Inheritance: A class can inherit attributes and methods from another class.

Polymorphism: Different classes can define methods with the same name, allowing for flexibility.

Abstraction: Hiding complex implementation details and showing only the essential features.

✅ Advantages of OOP in Python:
Advantage	Description
Modularity	Code is organized into classes and objects, making it easier to manage.
Reusability	Inheritance allows code reuse, reducing redundancy.
Scalability	Easy to extend and maintain large systems.
Encapsulation	Protects object data and improves security.
Improved Debugging	Classes make it easier to isolate and fix bugs.
Real-World Modeling	Code can represent real-world entities more naturally.
Polymorphism	Enables functions/methods to use objects of different types.



class student:

    def __init__(self,n,a,m1,m2):
        self.name=n
        self.age=a
        self.marks=m1
        self.telugu_marks=m2
    def info(self):
          return(self.name,self.age,self.marks)
    def avg(self):
         return(self.marks+self.telugu_marks)/2
class A(student):
    pass
    
       

obj=student('raju',22,98,45)
obj.A()
obj.info()
res=obj.avg()
print(res)

'''


                           #05/06/2025
        #MULTI INHERITENCE AND MULTIPUPLE INHERITENCE
#MULTI INHERITENCE:--multi inhertence is like a bottom upproch
#for example:-in a company(manager,employee,human)
'''
class human:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def info(self):
        print(self.name,self.age)
class employee(human):
    def __init__(self,name,age,empno,salary):
        super().__init__(name,age)
        self.empno=empno
        self.salary=salary
    def info(self):
        print(self.empno,self.salary)
        

class manager(employee):
    def __init__(self,name,age,empno,salary,rights):
        super().__init__(name,age,empno,salary)
        self.rights=rights
    def info(self):    
        print(self.name,self.age,self.empno,self.salary,self.rights)    
    
obj=manager('JKR',22,1,2000,'thagupothu')
obj.info()


'''
#polymorphisim
#polymorphism is also called as duck typing
'''
Polymorphism means one thing can have many forms.
In Python, the same function or method works in different ways depending on the object.

#for example:-
#import ramdom
class Dog:
    def sound(self):
        print('bow')
class Lion:
    def sound(self):
        print('king of forest')
class Ox:
    def sound(self):
        print('this is king of agriculture')

obj=Dog()
obj1=Lion()
obj2=Ox()

jkr=[obj,obj1,obj2]
res1={}
for i in jkr:
    res=i.sound()
    res1=res
print(res1)    

'''
#operator overloading
#add sum extrafuture or extra behaviour to user define variables is know as a operator overloading
#ex:=
'''

class student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def info(self):
        print(self.name,self.age)
    def __eq__(self,other):
        if self.name==other.name and self.age==other.age:
            return True
        else:
            return False
        
s1=student('jkr',100)
s2=student('jkr',100)
s1.info()
print(s1==s2)

'''
#property decorator
'''
1.In Python, the @property decorator is used to define a method as a read-only property. It allows a method to be accessed
like an attribute while still using getter logic behind the scenes.
2.Sometimes you want to hide how a value is calculated, but still let people access it like a normal variable.
'''

'''
#selection sort
x=[10,20,30,50,70]
min1=min(x)
print(min1)

'''
'''
x=[20,50,60,90,55,80]
min_value=min(x)
print(x)
'''
'''
x = False
y = True
print(not x or y and x)

'''
'''
x=[20,50,60,90,55,80]
f=float('-inf')
s=float('-inf')
for i in x:
    if i>f:
        s=f
        f=i
    if i>s and i<f:
        s=i
print(s)        

'''
'''
x=[20,50,60,90,55,80]
def higher(x):
    f=float('-inf')
    s=float('-inf')
    for i in x:
        if i>f:
            s=f
            f=i
        if i>s and i<f:
             s=i
    return s


print(higher(x))

'''
'''
def strong(num):
    temp=num
    fact_sum=0
    while num>0:
        digit=num%10
        f=1
        for i in range(1,digit+1):
            f*=i
            fact_sum+=f

        digit//=10

    return fact_sum
def check_strong(out):
    if num == out:
        print('strong number')


    else:
        print('not a strong number')
print(check_strong(strong(153)))

'''
'''
x=[20,50,60,90,55,80]

min_value=min(x)
print(min_value)
idx=x.index(min_value)
x[0],x[idx]=x[idx],x[0]
min_value=min(x[1:])
idx=x.index(min_value)
x[1],x[idx]=x[idx],x[1]

print(x)

    
'''
'''
def selection_sort(x):
    for i in range(len(x)-1):
        min_value=min(x[i:])
        idx=x.index(min_value,i)
        x[i],x[idx]=x[idx],x[i]
    print(x)
        
        
y=[20,50,60,90,55,80]
selection_sort(y)

'''

'''
y=[20,50,60,90,55,80]
for i in range(y):
    print(i)


'''
'''
s=' i am python developer'
output=''
for string in s:
    if string>='a' and string <= 'z':
        output+=chr(ord(string)-32)

    else:
        output+=string
    

print(output)
print(output.lower())
res=s.capitalize()
print(res)
print(output.upper())
'''
'''
s='i am python developer'
print(s[0])
res=s.capitalize()
print(res)
print(s.upper())
print(s.lower())
print(s.casefold())
print(s.title())
'''
#Uppercase → lowercase
#Lowercase → uppercase
#Numbers & symbols → unchanged
'''
print(s.swapcase())
print(s.find('developer'))
print(s.count("o"))
print(s.isalpha())
print(s.isdigit())
print(s.isalnum())
print(s.isupper())
print(s.islower())
print(s.isspace())

'''

'''
output={}
output[1]="one"
output[True]="true"
print(len(output))
print(bool(1))
'''

#exception handling
'''
try:
    amoount=8900
    balance=9000
except:
    
'''
'''
num=100
print(bin(num))

'''
'''
num= int(input('enter a num:'))
def swap(n):
    
    result=0
    place=1
    while n>0:
        digit=n%10
        if digit == 5:
            digit=1
        elif digit == 1:
            digit=5

        result=digit*place+result
        place*=10
        n//=10
    return result 

res=swap(num)
print(res)

'''
'''
while True:
    start=int(input('enter a starting num:'))
    end=int(input('enter a ending num:'))
    def strong_num(s,e):
        for num in range(s,e+1):
            temp=num
            fact_sum=0
            while temp>0:
                digit=temp%10
                fact=1
                for fact_digit in range(1,digit+1):
                    fact*=fact_digit
                fact_sum+=fact
                temp //= 10
            if fact_sum == num:
                print(num)
            

    strong_num(start,end)



'''
'''
while True:
    num=int(input('enter a num:-'))
    def total_sum(num,sum1=0):
        sum1+=num
        if num == 0:
            print('Total sum:-',sum1)
   
    total_sum(num)
      
'''

'''

def missing_num(num):
    min1=min(num)
    max1=max(num)
    for miss in range(min1,max1+1):
        if miss not in num:
            print('missing num is :',miss)
            break
    

missing_num([1,2,3,4,6])





'''
'''
def frequency_given_num(num):
    output={}
    for j in num:
        output[j]=num.count(j)
    return output

res=frequency_given_num([1,1,2,2,4,4,5,6,7,7,7])        
print(res)

'''
'''
def mejority_count(num):
    output={}
    for i in num:
        output[i]=num.count(i)
    for j in output.values():
        
'''
'''
def sort_int(num):
    for i in range(len(num)):
        if num[i] == int:
            num.sort()
            
        else:
           num[i]=i
    return num
res=sort_int([1,'py',2,'jk',3,4,'py',2])
print(res)


'''
'''
import math

n = int(input("Enter a number: "))

root = int(math.sqrt(n))

if root * root == n:
    print("Perfect Square")
else:
    print("Not a Perfect Square")

'''
'''
num= int(input('enter a number:'))
#num = 10
binary = ""

while num > 0:
    if num % 2 == 0:
        binary = "0" + binary
    else:
        binary = "1" + binary
    num = num // 2

print(binary)


'''
'''
     *  
    ***  
   *****  

'''
'''
def partten_3(rows):
    row=0
    while row<rows:
        print(' '*(rows-row-1)+'*'*(2*row+1))
        row-=1
    

partten_3(10)
'''
'''
def pattern(rows):
    row=0
    while row<rows:
        print(' '*row +'*'*(2*(rows-row)-1))
        row+=1

pattern(10)


'''

'''
def non_repeate(x):
    if len(x)==1:
        return True
    for i in x:
        if x.count(i)>1:
            return False
            break
    else:
        return True
def sub_string(s):
    s1=''
    for i in range(len(s)):
        for j in range(len(s)-1,-1,-1):
            if non_repeate(s[i:j]):
                if len(s[i:j])>len(s1):
                    s1=s[i:j]
    return s1
x='abaabcdaba'
print(sub_string(x))


'''

'''
s = "abaabcdaba"

longest = ""

for i in range(len(s)):
    temp = ""
    for j in range(i, len(s)):
        if s[j] not in temp:
            temp = temp + s[j]
        else:
            break
        
        if len(temp) > len(longest):
            longest = temp

print("Longest substring:", longest)

'''
def logest_substring(string):
    logest=''
    for i in range(i,len(string)):
        temp=''
        for j in range(i,len(string)):
            if string[j] not in temp:
                temp+=string[j]
            else:
                break
            if len(temp)>len(logest):
                logest=temp
    return logest
s=input('enter a strintg:')
print(logest_substring(s))































        
    













































            
        
        













        
