lst =["apple","grape", "banana", "orange", "nartjie", "watermelon","cucumber","mango", "peach", "strawberry", "bluberry", "rasberry"]
print("length of list is  ", len(lst) )
print("test element is  ", lst[0])
print("last element is  ", lst[-1])
lst.append('papaya')
print('updated list is ', lst)

lst.remove('nartjie')
print('updated list is ', lst)

lst.sort()
print('updated list is ', lst)

lst.pop(1)
print('updated list is ', lst)

lst.reverse()
print('reverse list is ', lst)

print('multiplication on list is ', lst*2)

lst = lst[:4]
print("slide list is ", lst)

lst.clear()
print('updated list is ', lst)