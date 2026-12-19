todays_orders = [
    'a','a','b','b','a','z'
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

