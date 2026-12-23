from data import items 

def add_item(item):
    for i in items:
        if i["item_code"]==item["item_code"]:
            print("item already exists")
            return
    if item["quantity"]<0:
        print("invalid quantity")
        return
    items.append(item)
    print("item added successfully")

def delete_item(item_code):
    for i in items:
        if i["item_code"]==item_code:
            items.remove(i) 
        print("item deleted successfully")
        return

    print("item not found")

def update_stock(item_code, change):

    for i in items:
        if i["item_code"] == item_code:

            if i["quantity"] + change < 0:
                print("Invalid quantity")
                return

            i["quantity"] += change
            print("Stock updated successfully")
            return

    print("Item not found")

def save_data():
    with open("warehouse.txt", "w") as f:
        for i in items:
            f.write(
                f'{i["item_code"]} {i["name"]} {i["category"]} '
                f'{i["location"]} {i["quantity"]} {i["minimum_level"]}\n'
            )
    print("data saved successfully")