# # name = "chandana"
# # message= "hello, I'm learning Python for backend and ai engineer roles"

# # print(name , message)

# # data = 10
# # data2= '10'
# # print(data + int(data2))

# # # letters and characters

# # word ='CAT_dog_lion_tiger_elephant_parrot'
# # print(len(word))
# # print(word[1])

# # text = "PYTHON"

# # print(text.lower())


# # user = input("Enter YES to confirm: ")
# # if user.upper() == "YES":
# #     print("confirmed")
# # elif user.lower() == "YES":
# #     print("confirmed")
# # else:
# #     print("retry")

# # name = input("enter your name: ")
# # print(name.strip() == "chandana")

# # msg="i like someone"
# # print(msg.replace("like" , "truly like "))

# # url = "http://google.com"
# # print(url.startswith("https"))
# # email = 'chandan66266@gmail.com'
# # print(email.endswith(".com"))

# # text = "chandana"
# # count = 0
# # for i in range(text):
# #     count += 1
# # print(count)

# # text = input("enter a string: ")
# # result =""
# # for char in text :
# #     ascii_value=ord(char)
# #     uppercase = chr(ascii_value - 32)
# #     result += uppercase
# # print(result)


# # text = input("enter a string: ")
# # result =""
# # for char in text :
# #     ascii_value=ord(char)
# #     lowercase = chr(ascii_value + 32)
# #     result += lowercase
# # print(result)


# # text =input("enter your text here: ")
# # result=""
# # for char in text:
# #     result  = char + result
# # print(result)

# # text = input("enter your text here: ")
# # target =input("enter your target: ")
# # count = 0
# # for char in text:
# #     if char == target:
# #         count += 1
# # print(count)

# text = input("Enter your text: ")
# sub = input("Enter your substring: ")

# found = -1

# for i in range(len(text) - len(sub) + 1):
#     match = True

#     for j in range(len(sub)):
#         if text[i + j] != sub[j]:
#             match = False
#             break

#     if match:
#         found = i
#         break

# print(found)

# count = 0
# for char in text:
#     count += 1
# print(count)
# text = input("enter a string: ")

# result = ""
# for char in text:
#     result = char + result
# print(result)


# appear = input("enter a string: ")
# target = input("enter element to search: ")
# count = 0
# for char in appear:
#     if char ==target:
#         count += 1
# print(count)

# text = input("enter a string: ")
# result = text[::-1]
# if text == result:
#     print("palindrome")
# else:
#     print("not a palindrome")

# text = input("enter a string : ").lower()
# vowels = 'aeiou'
# vowels_count = 0
# consonant_count =0
# for char in text:
#     if char.isalpha():
#         if char in vowels:
#             vowels_count += 1
#         else:
#             consonant_count +=1
        
# print("Vowels:", vowels_count)
# print("Consonants:", consonant_count)


from collections import Counter

text = input("Enter a string: ")
frequency = Counter(text)

print(frequency)
