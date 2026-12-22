todays_orders = [
    
    'burger' , 'mango lassi' , 'pizza' , 'burger' , 'pizza' , 'chocolate' ,
    'pizza', 'burger' , 'ice-cream', 'burger','pizza','pizza' , 'chocolate latte' , 'mocha drink','burger','chocolate'
]

def count_the_orders(orders):
    pairs={}
    for food in orders:
        if food in pairs:
            pairs[food] +=1
        else:
            pairs[food] = 1
    return pairs
result=count_the_orders(todays_orders)
print(result)


# yest_orders= [
#     'burger' , 'mango lassi' , 'pizza' , 'burger' , 'pizza' , 'chocolate' ,
#     'pizza', 'burger' , 'ice-cream', 'burger','pizza','pizza' , 'chocolate latte' , 'mocha drink','burger','chocolate'
#     ]

# def count_orders(orders):
#     d={}
#     for food in orders:
#         if food in d:
#             d[food] += 1
#         else:
#             d[food] = 1
#     return d
# result = count_orders(yest_orders)
# print(result)

