# shallow copy vs deep copy
# a = [1,2,4 ,[2,6,6]]
# b = a.copy()
# b.append(444444)
# print(a)
# print(b)

# import copy

# a  = [1,2,[3,4]]
# b = copy.deepcopy(a)
# b[2].append(5)
# print(a)
# print(b)

# ages= [20,21,111,11,34,5,67,8]
# print(ages)
# total = sum(ages)
# print(total)
# maxi = max(ages)
# print(maxi)
# total = 0
# for i in range(len(ages)):
#     total += ages[i]
#     i += 1
# print(total)


# my_list = [10,20,30,40,50]
# new_list=[111111111111111111111]
# my_list.append(new_list)
# print(my_list)


# a = [1, 3]
# a.extend([3,4])
# print(a)

# s = []
# s.extend("abc")
# s.insert(-1, "gb")
# print(s)

# names = ['chandana', 'basavaraj' , 'sheela', 'somu']
# names.pop()
# print(names)

# numbers = [12,1222222,3444,6666,1222222,1111111111111111]
# numbers.sort(reverse=True)
# print(numbers)

# numbers = [1 ,2,3,44,2,1,1,2,3,1,1,2]
# print(numbers.count(2))

# print(my_list[0])
# print(my_list[-1])
# print(my_list[::-1])

# list = input("enter 10 elements: ")
# target = input("enter your target element: ")
# for i in range(len(list)):
#     if target in list :
#         print("found", )
       
#     elif target not in list:
#         print("element not found ")
#     else:
#         print("nothing to execute")
#     i+= 1



# list_ele = list(input("enter your list: "))
# count= 0
# for i in list_ele:
#     count += 1
# print(count)


# lists  = [10,20,30,40,50]
# total = 0
# for i in lists:
#     total += i
# print(total)



# lists  =list(map(int,input("enter numbers: ").split()))
# maximum = lists[0]
# for i in lists:
#     if i > maximum:
#         maximum = i
# print(maximum)

# small = list(map(int,input("enter numbers: ").split()))
# mini = small[0]
# for i in small:
#     if i < mini:
#         mini = i
# print(mini)

# numbers = list(map(int, input("enter series of numbers: ").split()))
# target = int(input("enter a number to search: "))
# count = 0
# for i in numbers:
#     if i == target:
#         count += 1
# print(count)

# numbers = list(map(int, input("enter series of numbers: ").split()))
# target = int(input("enter a number to search: "))
# found = False
# for i in range(len(numbers)):
#     if numbers[i] == target:
#         print(i)
#         found = True
#         break
# if not found:
#     print(-1)
    

# original_text = input("enter a string: ")
# old = input("enter a old word: ")
# new = input("enter new word to replace: ")

# result =""
# i =0
# while i < len(original_text):
#     match = True
#     if i + len(old) <= len(original_text):
# new += result
# i+=1
# print(result)


numbers = list(map(int, input("Enter numbers: ").split()))

position = int(input("Enter position: "))
new_element = int(input("Enter new element: "))

empty_list = []

i = 0

while i < position:
    empty_list += [numbers[i]]
    i += 1

empty_list += [new_element]

while i < len(numbers):
    empty_list += [numbers[i]]
    i += 1

print(empty_list)

