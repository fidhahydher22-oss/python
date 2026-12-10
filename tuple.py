t=(10,)
print(t,type(t))

t=(10,20,30,40)
print(t[::-1])

t = (1,2,3,4)
temp = list(t)
temp[1]=5
t = tuple(temp)

t1 = (1,2,3)
t2 =(1,2,3)
print(t1+t2)

t = (1,2,3,4,5)
print(t[::-1])

t = (10,20,30,40,50)
l = list(t)
l[2]=99
t = tuple(l)
print(t)

t1 = ("hello",)
t = tuple(t1)
print(t)

