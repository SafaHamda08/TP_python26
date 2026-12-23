from managment import add_item,delete_item,update_stock,save_data
from display import search_item,display_low_stock,display_items,display_top_category

def display_menu():
    print("1. Ajouter un article" ) 
    print("2. Supprimer un article")
    print("3. Rechercher un article")
    print("4. Afficher les articles a reapprovisionner")
    print("5. Afficher tous les articles")
    print("6. Modifier le stock")
    print("7. Afficher la categorie la plus representee") 
    print("0. Quitter" )

def main():
    while True:
        display_menu()
        choice=input("entrer votre choix:")
        if choice=="1":
            item={
                    "item_code":input("entrer item code"),
                    "name":input("entrer item name"),
                    "category":input("entrer item category"),
                    "location":input("entrer item location"),
                    "quantity":int(input("entrer item quantity")),
                    "minimum_level":int(input("entrer item minimum_level")),
            }
            add_item(item)
        elif choice=="2":
            code=input("entrer item code:")
            delete_item(code)
        elif choice=="3":
            code=input("entrer item code:")
            search_item(code)
        elif choice=="4":
            display_low_stock()
        elif choice=="5":
            display_items()
        elif choice=="6":
            code = input("entrer item code: ")
            change = int(input("entrer stock change: "))
            update_stock(code,change)
        elif choice=="7":
            display_top_category()
        elif choice=="0":
            save_data()
            print("au revoir")
            break

if __name__ == "__main__":
    main()
