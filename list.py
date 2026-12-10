list = [10,20,30,40,50,60]
print(list[::-1])
print(list[1:5])

list = [10,20,30,40,50]
list.insert(2,25)
print(list)

list = [1,2,3,4,5,6]
print(list[:-2])

list = [10,20,30,40,50,60]
print(list.index(40))

list = [1,2,3]
list.extend([4,5,6])
print(list)

list = [10,20,30,40,50]
list[1:4] = [100,200,300]
print(list)