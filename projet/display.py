from data import items

def search_item(item_code):

    for i in items:
        if i["item_code"]==item_code:
            print(i)
            return
    print("item not found")

def display_low_stock():
    for i in items:
        if i["quantity"]<=i["minimum_level"]:
            print(i)

def display_items():
    for i in items:
        print(i)

def display_top_category():

    categories={}

    for i in items:
        category=i["category"]

        if category in categories:
            categories[category]+=1
        else:
            categories[category]=1

    top=max(categories,key=categories.get)
    print(top)

