'''tup = (10,20,30)

print(len(tup))'''

'''t = (10,20,30,40)
print(t.count(10))'''

'''t=(10,20,10,10,30)
print(t.index(10))'''


'''t=(40,10,30,20)
t1=sorted(t)
print(t1)'''


'''t=(40,10,30,20)
t1=sorted(t,reverse=True)
print (t1)'''


'''t=(40,10,30,20)
print(min(t))
print(max(t))'''


'''a=10
b=20
c=30
d=40

t=a,b,c,d
print(t)'''

'''list = [10,20,30,40]
t = tuple(list)

print(t)

t = tuple(range(10,20,2))
print(t)'''


'''d = {}
n = int (input("enter your number :"))
for i in range (n):
    key = input("enter your key :")
    value = input("enter your value :")
    d[key]=value
print (d)'''


'''d = {
    "name":"ranjana",
    "class": "jsd",
    "coach name":"manav sir",
    "age":20
}
print (d)'''



'''c  = {'india':'delhi','pakistan':'islambad','ugada':'kampala'}
c.clear()
print (c)'''


'''c  = {'india':'delhi','pakistan':'islambad','ugada':'kampala'}
c2=c.copy()
print (c)
print (c2)'''



'''d = {'india':'delhi','pakistan':'islambad','ugada':'kampala'}
print(d.get("india"))'''


'''d = {'india':'delhi','pakistan':'islambad','ugada':'kampala'}
print (d.items())'''


'''ndia':'delhi','pakistan':'islambad','ugada':'kampala'}
key = {"key1","key2","key3"}

d = d.fromkeys(key , 0)

print (d)'''


''' {'india':'delhi','pakistan':'islambad','ugada':'kampala'}
print (d.keys())'''

''' {"name":"ranjana","class":12}     
d2 = {"teacher":"mnv sir","jobrole":"JSD"} 

d1.update(d2)
print(d1)'''



''' {"name":"ranjana","jobrole":"jsd"}
print(d.pop("name"))'''



'''s = {10,20,30,40}
s.add(100)
print(s)'''

'''s = {10,20,30,40}
list = [1,2,3,4]
s.update(list)
print (s)'''


'''s = {10,20,30,40}
s1=s.copy()
print(s1)'''


'''s = {10,20,30}
s.pop()
print(s)'''


'''s = {10,20,30}
s.remove(30)
print(s)'''


'''s = {10,20,30}
s.discard(20)
print(s)'''


'''s={20,40,50,90}
s.clear()
print(s)'''


'''s1 = {1,2,3,4}
s2 = {1,7,8,9}
print(s1.union(s2))'''
# print (s1|s2)

'''s1 = {1,2,3,4}
s2 = {1,7,8,9}
print(s1.intersection(s2))'''
#print (s1&s2)

'''s1 = {1,2,3,4}
s2 = {1,7,8,9}
print(s1.difference(s2))
# print(s1-s2)'''


# oops 
'''class phone :
    def __init__(self,brand,model,price):
        self.brand = brand
        self.model = model 
        self.price = price 

    def fullname(self):
        return f"{self.brand} {self.model} {self.price}rs"
    

a = phone ("iphone","17 pro max",170000)
b = phone ("iphone","16 pro max",100000)

print (a.fullname())
print (b.fullname())'''


'''class car :
    def __init__(self,brand,model,price):
        self.brand = brand
        self.model = model 
        self.price = price 

    def fullname(self):
        return f"{self.brand} {self.model} {self.price}rs"
    
a = car ("tata",2023,1000000)
b = car ("maruti suzuki",2026,2000000)

print (a.fullname())
print (b.fullname())'''


'''class phone :
    def __init__(self,brand,model,price):
        self.brand = brand
        self.model = model 
        self.price = price 

    

obj = phone ("iphone","16 pro max",100000)

print (obj.__dict__)'''


'''class movie :
    def __init__(self,moviename,budget,boxoffice,director,actor):
        self.moviename = moviename
        self.budget = budget
        self.boxoffice = boxoffice
        self.director = director
        self.actor = actor

obj = movie("pushpa","10cr","15cr","chandrapal","aluu arjun")

print(obj.__dict__)'''


'''class car :
    def __init__(self,brand,model,price):
        self.brand = brand
        self.model = model
        self.price = price

    def fullname(self):
        return f"{self.brand} {self.model} {self.price}"
    

class car_ev(car):
    def __init__(self,brand,model,price,battery):
        super().__init__(brand,model,price)
        self.battery = battery

    def fullname(self):
        return f"{self.brand} {self.model} {self.price} {self.battery}"
    
a = car_ev("tasla","s",1234567,"187km")
print (a.fullname())'''


'''class car :
    def __init__(self,brand,model,price):
        self.brand = brand
        self.model = model
        self.price = price 

    def fullname (self):
        return f"{self.brand} {self.model} {self.price}"
    

class car_pet(car):
    def __init__(self,brand,model,price,petrol):
        super().__init__(brand,model,price)
        self.petrol = petrol
    
    def fullname(self):
        return f"{self.brand} {self.model} {self.price} {self.petrol}"

a = car_pet("tasla","f",100000000,"15l")
print (a.fullname())'''



'''class student :
    def __init__(self,name,age,gender):
        self.name = name
        self.age = age
        self.gender = gender

    def fullname(self):
        return f"{self.name} {self.age} {self.gender}"
    
class student_emp(student):
    def __init__(self,name,age,gender,course):
        super().__init__(name,age,gender)
        self.course = course

    def fullname (self):
        return f"{self.name} {self.age} {self.gender} {self.course}"
    
a = student_emp("ranjana",20,"female","JSD")
print (a.fullname())'''

'''
def func(i, +n):
    print ("i = ",i)
    print (n)

func(0)
func(40,50)
func(1,2,3)
func(1000,2000,3000,4000)'''