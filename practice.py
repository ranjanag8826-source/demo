#print("hello world")

# ARITHMENTIC OPERATORS
'''a = 10
b=20
c = a+b
print(c)'''

#ASSIGMENTS OPERATORS
'''a = 2-1
print (a)
b = 6 
b += 3
print (b)'''

# comparison 
'''d = 5>4
print (d) # return alwasys in BOOLEAN
# Logical operators

e = True or False
print (e)

# return the types of data
a = "harry"
t = type (a) #class <int>

print (t)

# changing the type of data
a = "31.11"
b = float(a) # a but the type should be float
t = type (b)
print (t)'''


'''a = int(input("enter number: 1 "))

b = int(input("enter number: 2 "))

print ("number a is : " , a)
print ("number b is : ", b)
print ("sum is ", a + b) '''


'''a=28
b=67
print(a+b)

a =50
b=5
print("remainder when a is divided by b is " , a%b)'''


'''a = input ("enter the value of a ")
print (type(a))'''


'''a = int (input("enter number 1: "))
b = int (input("enter number 2: "))

print ("a is greater than b is ", a>b)'''


'''a = int (input("enter number 1: "))
b = int (input("enter number 2: "))

print ("the average of these two number is ", a+b/2)'''


'''a = int (input("enter your number 1: "))


print ("the square of the number is ", a**2)'''


# STRINGS

'''name = "Harry"

nameshort = name[0:3] # start from index 0 all the way till 3

print (nameshort)
character1 = name[1]
print(character1)


name = "harry"

print(name[-4:-1])
print(name[1:4])
print(name[1: ])'''

'''word = "amazing"
a = word[1:6:2]
print(a)

b = word[0:]
print(b)'''

# STRINGS FUNCTIONS
'''name = "harry"
print(len(name))
print(name.endswith("rry"))
print(name.startswith("ha"))
print(name.capitalize()) 
print(name.upper())
print(name.lower())
print(name.title())'''


'''name = "ranjana"
print (name.replace("ranjana","princess"))'''

'''a = "ranjana is a good girl"
print(a.replace("ranjana","princess"))'''


# ESCAPE SEQUENCE CHARACTERS
'''a = " ranjana is a good girl \n but not a bad \n girl"
a = " ranjana is a good girl \n but not a bad \" girl\"" 
a = " ranjana is a good girl \n but not a bad \' girl\'" 
print(a)'''



'''name = input("enter your name ")

print (f"Good Afternoon, {name}")'''

# replace

'''letter = dear <|name|>,
you are selected!
<|date|>

print(letter.replace("<|name|>","ranjana").replace("<|date|>","24 september 2025"))

# DOUBLE SPACE
name = "ranjna is a good   girl "
print(name.find("  "))


name = "ranjna is a good   girl "
print(name.replace("  ","  "))
print(name)''' # strings are immutable which means that you cannot change them by running functions on them

#using the new line and tab
'''latter = "dear ranjana,\n\t this python coure is nice .\n Thanks!"
print(latter)'''


#LIST

'''friends=["apple","orange",3,546.446,"aakash","rohan"]
print(friends[0]) # unlike strings lists are mutable
friends[0] = "grapes"
print(friends[0])
print(friends[1:4])'''


# LIST METHODS ## APPEND (ADD UP IN AND)
'''friends=["apple","orange",3,546.446,"aakash","rohan"]
print(friends)

friends.append("ranjana")
print(friends)'''


'''L1 = [12,5,7,4,1]
#L1.sort()
#L1.reverse() 
#L1.insert(3,57447) ## insert 57447 such that its index in the list is 3 
#print(L1.pop(3))
L1.remove(12)
print(L1)
'''

# TUPLE 

'''a=(1,829,57287,548)
print(type(a))'''


'''a=(1,829,57287,548)
no = a.count(829)
i = a.index(548)

print(i)


t1 = (1,2,3)
t2 = (4,5,6)
concatenated = t1+t2
print(concatenated)


t1 = (1,2,3)
repeated = t1*3
print(repeated)

t1 = (1,2,3)
print(2 in t1)
print(5 in t1)

t1 =(1,2,3,4)
print(len(t1))
print(min(t1))
print(max(t1))

slice = t1[1:4]
print(slice)'''

'''marks = []
f1 = input("enter fruit name :")
marks.append(f1)
f2 = input("enter fruit name :")
marks.append(f2)
f3 = input("enter fruit name :")
marks.append(f3)
f4 = input("enter fruit name :")
marks.append(f4)
f5 = input("enter fruit name :")
marks.append(f5)

print(marks)'''

# SORTED
'''marks = [] 
f1 = int(input("enter marks here :"))
marks.append(f1)
f2 = int(input("enter marks here :"))
marks.append(f2)
f3 = int(input("enter marks here :"))
marks.append(f3)
f4 = int( input("enter marks here :"))
marks.append(f4)
f5 = int(input("enter marks here :"))
marks.append(f5)

marks.sort()
print(marks)'''

#SUM
'''l = (1,2,3,4)
print(sum(l))

a = (4,0,0,16,0,2,0)
n = a.count(0)
print(n)'''


# DISTIONARY AND SETS
'''marks = {
    "ranjana":100,
    "subham":35,
    "rohan":45
}

#print(marks,type(marks))
print(marks["ranjana"])'''

#methods of DISTIONARY
'''d = {}  # empty distionary
marks = {
    "ranjana":46,
    "subham":80,
    "3":"harry"
}
#print(marks.items())
#print(marks.keys())
#print(marks.values())
#marks.update({"ranjana":99,"kanika":100})
#print(marks)
#print(marks.get("ranjana2")) # prints NONE
#print(marks["ranjana2"]) # RETURN AN ERROR
print(marks.pop("ranjana"))'''

# SETS
'''s = {3,5,9}

d = set() # dont use s = {} as it will create an empty dictionary

s = {3,671,69,"ranjana"}
print(s , type(s))

s.add(900)
print(s ,type(s))

s.remove(3)
print(s)

s.pop()
print(s)

s.clear()
print(s)'''

'''s1 = {2,6,7,9}
s2 = {5,8,2,6}

print(s1.union(s2))
print(s1.intersection(s2))'''


# q1
'''words = {
    "madad":"help",
    "kursi":"chair",
    "billi":"cat"        
 }
word = input("enter the word you want meaning of: ")
print(words[word])'''

#q2
'''s = set()
n = input("enter number  : ")
s.add(int(n))
n = input("enter number  : ")
s.add(int(n))
n = input("enter number  : ")
s.add(int(n))
n = input("enter number  : ")
s.add(int(n))
n = input("enter number  : ")
s.add(int(n))
n = input("enter number  : ")
s.add(int(n))
n = input("enter number  : ")
s.add(int(n))

print(s)
'''

#q3
'''s = set()
s.add(18)
s.add("18")
print(s)'''


'''s = set()
s.add(20)
s.add(20.0)
s.add('20')

print(len(s))''' # the floating point are include and give true answer


#q6
'''d = {}

name = input("enter friends name : ")
lang = input("enter language name: ")
d.update({name : lang})
name = input("enter friends name : ")
lang = input("enter language name: ")
d.update({name : lang})
name = input("enter friends name : ")
lang = input("enter language name: ")
d.update({name : lang})
name = input("enter friends name : ")
lang = input("enter language name: ")
d.update({name : lang})
name = input("enter friends name : ")
lang = input("enter language name: ")
d.update({name : lang})

print(d)'''


#q7
'''s = {8,7,12,"ranjana",[1,2]}

s[4][0] = 9 '''
# cannat even have a list element in a set bacouse sets in python require all element to be immutable.


# conditionals
# if elif and else ladder
'''a = int(input("enter your age: "))

if(a>18):
    print("you are above the age of consent")
    print("good for you")

elif(a<0):
    print("you are entering an invalid age")

elif(a==0):
    print("you are entering 0 which is not a valid age")

else:
    print("you are below the age of consent")

print("end of program")'''


'''a = int(input("enter your age: "))

# if statement no: 1
if (a%2 == 0):
    print("a is even")

# if statement no: 2
if(a>=18):
    print("you are above the age of consent")
    print("good for you")

elif(a<0):
    print("you are entering an invalid age")

elif(a==0):
    print("you are entering 0 which is not a valid age")

else:
    print("you are below the age of consent")

print("end of program")
'''

# Q1
'''a1 = int(input("enter your number 1: "))
a2= int(input("enter your number 2: "))
a3 = int(input("enter your number 3: "))
a4 = int(input("enter your number 4: "))
 
if(a1>a2 and a1>a3 and a1>4):
    print("greatest number is a1:",a1)

elif(a1>a2 and a1>a3 and a1>4):
    print("greatest number is a1:",a1)
elif(a2>a2 and a2>a3 and a2>4):
    print("greatest number is a2:",a2)
elif(a3>a2 and a3>a3 and a3>4):
    print("greatest number is a3:",a3)
elif(a4>a2 and a4>a3 and a4>3):
    print("greatest number is a4:",a4)'''


#Q2
'''marks1 = int(input("enter marks 1: "))
mark2 = int(input("enter marks 2: "))
marks3 = int(input("enter marks 3: "))

# check for total percentage
total_percentage = (100* (marks1 + mark2 + marks3))/300

if(total_percentage>=40):
    print("you are pass:", total_percentage)

else:
    print("you are fail")'''


'''
marks1 = int(input("enter marks 1: "))
mark2 = int(input("enter marks 2: "))
marks3 = int(input("enter marks 3: "))

# check for total percentage
total_percentage = (100* (marks1 + mark2 + marks3))/300    # percentage

if(total_percentage>=40 and marks1>=33 and mark2>=33 and marks3>=33):
    print("you are pass:", total_percentage)

else:
    print("you are fail" , total_percentage)    '''


#Q3
'''p1 = "make a lot of money"
p2 = "buy now"
p3 = "subscribe this"
p4 = "click this"

massage = input("enter the comment: ")

if((p1 in massage) or (p2 in massage) or (p3 in massage) or (p4 in massage)):
    print("this comment is a spam")

else:
    print("this comment is not a spam")'''

#Q4
'''
username = input("enter username: ")

if(len(username)<10):
    print("your name is contains less than 10 characters")

else:
    print("all is well")'''

#Q5
'''l = ["harry","ranjana","kanika","subham"]

name = input("enter your name: ")

if(name in l):
    print("your name is in the list")

else:
    print("your name is not in the list")'''


#Q6
'''marks = int(input("enter your marks: "))

if(marks<=100 and marks>=90):
    grade = "ex"
elif(marks<90 and marks>=80):
    grade = "A"
elif(marks<80 and marks>=70):
    grade = "B"
elif(marks<70 and marks>=60):
    grade = "C"
elif(marks<60 and marks>=50):
    grade = "D"
elif(marks<50):
    grade = "F"

print("your grade is:",grade)'''


#Q7
'''post = input("enter the post ")

if ("ranjana".lower() in post.lower()):
    print("this post is talking about ranjana")

else:
    print("this post id not talking about ranjana")'''


# LOOPS

'''for i in range(1,6):
    print(i)

i = 1
while (i<6):
    print(i)
    i +=1

i = 0
while (i<6):
    print("ranjana")
    i +=1'''

'''l = [1,"ranjana",3,4,8,"kanika"]

i = 0
while (i<len(l)):
    print(l[i])
    i +=1'''


'''for i in range (0,100,5):
    print(i)

#loops with list    
l = [4,7,89,52,7,10,13]
for i in l :
    print(i)'''

#loops with strings
'''s = "ranjana"
for i in s :
    print(i)

l = [1,4,8,5]
for item in l:
    print(item)

else:
    print("done") '''# this is printed when the loop exhausts !


for i in range(100):
    if(i == 34):
        break # exit the loop right now
    print(i)






