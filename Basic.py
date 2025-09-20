"""
----------------------------------( Indentifier )----------------------------------------

An identifier is name having a few letter, number and specailcharacters  _(underscore)
It should always start with non-numeric character, also used to identify a variable,function,symbolic
constant,class etc...P1 , Reds, number, num_1 valid syntax.

Pyhton is case sensitive programming languge : a,b,c,.....A,B,C

""" 


"""
----------------------------------( Keywords and Reserved words )-------------------------------------

False      None       True       and        as         assert     async
await      break      class      continue   def        del        elif
else       except     finally    for        from       global     if
import     in         is         lambda     nonlocal   not        or
pass       raise      return     try        while      with       yield

""" 


"""
----------------------------------( Constant )-------------------------------------

There are NO CONSTANT in python like C,java,C++, In python its not possible to define Constant value....Constant are usally
defined on module level and written in all Capital letter with underscores separating words value can be changed.

Ex : PI, TOTAL, MIN_VALUE

""" 


"""
----------------------------------( Variable )-------------------------------------

variable is an identifier or name, connected to memory location....... a = 10
In Python variable is considered as tag that is tied to same value. Pyhton consider value as object.

a = 10
a = 20

Since value 10 becomes unreferenced object, its is removed by garbage collector.
  Every variable name should start with alpha and underscore(_)
  No space are allowed in variable decleration
  Except underscore(_) no other special symbol is allowed
  A varible is written with combination of letters, number and spcial charcters_(underscore)
No Reserved keyword

a = 10
a
id(a)
140706407932848

a = 20
a
id(b)
140706407933168
""" 

'''
----------------------------------( Data type )-------------------------------------

Datatype represents the type of data stored into variable or memory

1> Built in data type : None type, Numeric type, Sequences, Sets, Mappings.

None Data type : An object doesn't contain any value.
Numeric type : Int, Float, Complex, Boolean, Sequence

#int
y = 10
print(y)
type(y)

#float
price = 25.56
print(price)
type(price)

#Complex : a = Real part of number
        : b = Imaginary part of number
        : j or J = square root value of -1
        : a and b may contain integer or float number
    EX  : 5+7j, 0.8+2j
    Com : 5+7j

    com = 5+7j
    print(com)
    type(com)

#Boolean Type : its represents value of True or False.....1 True and 0 False.
True + True = 2
True - False = 1

#Sequence Type : String, List, Tuple, Range, set, Mapping and Dict/ Dictionary.

#String : String represents groups of characters. EX = "Hello", "MY name is:", 'Rahul'
str1 = "Rahul"
print(str1)
type(str1)

#List : List Represents a group of elements. A list can store different type of elements which can be modified. List are 
dynamic which means size is not fixed. using square brackets[].

data = [10, 20, -50, 21.3, "Rahul"]
print(data)
print(data[2])
type(data)
data[1] = 40

#Tuple : A typle conatins a group of elements which can be different types. It is similar to List but Tuple are Read-Only
which means we can not modify its element. Tuples are represented using parentheses().

data1 = (10, 20, -50, 31.5, "Rahul")
print(data1)
data1[0]
type(data1)
data1[2] = 40 //Its shows Error

#Range Range represents sequnces of numbers. The numbers in the range are not modifiable
EX : rg=range(5)     0 1 2 3 4
   : rg=range(10,20,2)  10 12 14 16 18

rg = range(5)
rg[1]     //1
rg[2]     //2

rgb = range(10, 20, 2)
rgb[0]   //10
rgb[1]   //12
rgb[-1]  //18
type(rgb)

#Set : A set is an unordered collection of elements much like a set in mathematics. the oders of elemets is not maintained
in the sets. Its means the elements may not appear in same oder as they are entered into set.

Set does not accept duplicated elements.
Set are undordered so we can not access its elements using index.....its using curly brackets{}.

data = {10, 20, 30,"Rahul", "Raj", 40}
data = {10, 20, 30,"Rahul","Raj", 40, 10, 20}

data = {10, 20, 30,"Rahul", "Raj", 40}
print(data)    //{"Raj" ,30, 20, "Rahul", 10, 40}
print(data[0])   //Its Error Set are undordered so we can not access its elements using index

d = {10, 20, 30, 40, 10, 10}
print(d)     //{40, 10, 20, 30}  Set does not accept duplicated elements.
type(d)

#Mapping and Dict/ Dictionary : A maps represents a group of elements in the form of key value pairs.

data = {101 : 'Rahul', 102 : "Deeksha", 103 : "Siya"}
data = {'Rahul' : 70000, "Deeksha" : 3400, "Siya" : 40000}

mp = {101 : 'Rahul', 102 : "Deeksha", 103 : "Siya"}
print(mp) //{101 : 'Rahul', 102 : "Deeksha", 103 : "Siya"}
mp[101]   //'Rahul'
type(mp)


2> User Defined data type : Array, Class, Module.

'''


'''
----------------------------------( Declaring and Initializing )-------------------------------------

a = 10
print (a)

a = 10
b = 10
c = 10
d = 10

a = b = c = d = 10
print (a)
print (b)
print (c)
print (d)

a = 10
b = 10.23
c = 'Rahuls'
d = "Prajapati"

a, b, c, d = 10, 10.3, 'Rahuls', "Prajapati"
'''


'''
----------------------------------( Arithmetic operators )-------------------------------------

Arthmetic operators : +add, -sub, /division, *multiplication, %Modulus, **Exponent, //Integer Division/floor Division.

print(4+2)
a = 4
b = 2
add = a + b
sub = a - b
mult = a * b
div = a / b
modulus = a % b
expo = a ** b
integer = a // b
print(add)
print(sub)
print(mult)
print(div)
print(modulus)
print(expo)
print(integer)

Realation operators / Comparsion operators : <, >, <=, >=, ==, !=
print(5<2)    //False
print(5>2)    //True
print(5<=2)    //False
print(5>=2)    //True
print(5!==2)    //True

Logical operators : and, or, not
(5<2) and (5>3) : False
(5<2) or (5>3) : True
not (5<2) : True

# Logica and
a = 5
b = 2
c = 3
print(a>b and a>c)  //True
print(a>b and a<c)  //False
print(a<b and a>c)  //False
print(a<b and a<c)  //False

a = 5
b = 2
c = 100
d = 200
print(a>b and c )   //100
print(a>b and c and d )   //200
print(a<b and c )   //False

# Logica or : both of one value need to right

a = 5
b = 2
c = 3
d = 200
print(a>b or a>c)    //True
print(a>b or a<c)    //True
print(a<b or a<c)    //False
print(a>b or c)      //True
print(a>b or c or d)    //True
print(a<b or c )        //3

# Logica not
a = 5
b = 2
print(not(a>b))        //False

Assignment operators : 

a = 10
b = 20
print(a+b)     //30

m = 15
m += 10
print(m)      //25

m = 15
m -= 10
print(m)      //5

m = 15
m *= 10
print(m)      //150

m = 15
m /= 10
print(m)      //1.5

m = 15
m %= 10
print(m)      //5

m = 15
m **= 2
print(m)      //225

m = 15
m //= 10
print(m)      //1

Bitwise operators : 
Membership operators : 
Identity operators : 


'''


'''
----------------------------------( Data type )-------------------------------------



'''