# names=['chandana','rupa','sri']
# marks=[20,12,1111]

# for a,b in zip(names,marks):
#     print(a,b)

data = [ ('A',1),('B',2),('C',3)]

names,marks= zip(*data)
print(names, marks)