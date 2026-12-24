# days = ('monday' , 'tue', 'wed')
# print(days)
# days[0] = 'jdasjd'
# print(days)

# x = (10,20,30,0,20,202,202,202020202,)
# # print(type((x)))
# # for a in x:
# #     print(a)

# print(x.count(202))

# print(x.index(202))


# numbers = tuple(map(int,input("enter numbers: ").split()))
# print(len(numbers))

# numbers = tuple(map(int,input("enter numbers: ").split()))
# count = 0
# for i in numbers:
#     count += 1

# print(count)



# numbers = tuple(map(int,input("enter numbers: ").split()))
# target = int(input("enter a number to count its frequency: "))
# count = 0
# for i in numbers:
#     if i == target:
#         count+=1
# print(count)

# print(numbers.count(target))
# print(numbers)

# print(count(numbers))



# numbers = tuple(map(int, input("enter numbers: ").split()))
# target = int(input("enter a target: "))
# # print(numbers.index(target))

# position = 0
# for i in numbers:
#     if i == target:
#         print(position)
#         break

#     position += 1



# numbers = tuple(map(int, input("enter numbers: ").split()))
# target = int(input("enter a target: "))
# # if target in numbers:
# #     print("element found")

# found = False
# for i in numbers:
#     if i ==target:
#         found  = True
#         break

# print("element found")


# numbers = tuple(map(int, input("enter numbers: ").split()))
# print(min(numbers))

# element = numbers[0]
# for i in numbers:
#     if i < element:
#         element = i
# print(element)


# numbers = tuple(map(int, input("enter numbers: ").split()))
# print(sum(numbers))
# total = 0
# sumss = 0
# for i in numbers:
#     sumss += i
# print(sumss)

# numbers = tuple(map(int, input("enter numbers: ").split()))
# print(list(numbers))

# new_list = []

# for i in numbers:
#     new_list.append(i)
# print(new_list)

# numbers = list(map(int, input("enter numbers to convert it into list: ").split()))
# tuple1 = ()
# for i in numbers:
#     tuple1 = tuple1 + (i,)
    
    
# print(tuple1)


# # print(tuple(numbers))


# result = reversed(numbers)
# print(tuple(result))

# result = ()
# i = len(numbers) - 1
# while i >= 0:
#     result += (numbers[i],)
#     i -=1
# print(result)

# numbers = tuple(map(int, input("enter numbers: ").split()))
# position = int(input("enter position to insert: "))
# element = int(input("enter element to fix in mentioned position: "))

# result = numbers[:position] + (element,) + numbers[position:]
# print(result)

