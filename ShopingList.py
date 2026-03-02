class ShoppingList:

    def __init__(self,list_name):
        self.list_name = list_name
        self.items = []


    def add_item(self,item):
        self.items.append(item)

    def mark_item_as_pur(self,item_name):
        for item in self.items:
            if item.item_name == item_name:
                item.mark_as_purchased()
                return
        print("המוצר סומן ב V")

    def display_list(self):
        for item in self.items:
            print(f"{item.item_name} and {item.mark_as_purchased}")

class ShoppingItem:

    def __init__(self,item_name):
        self.item_name = item_name
        self.purchased = False

    def mark_as_purchased(self):
        self.purchased = True


class ShoppingListApp:

    def __init__(self):
        self.shopping_lists = []


    def create_shopping_list(self,list_name):
        if self._find_shopping_list(list_name):
            print("shopping list exist")
            return
        shopping_list = ShoppingList(list_name)
        self.shopping_lists.append(shopping_list)
        print(f"shopping list {list_name} created!")

    def add_item_to_list(self,list_name,item_name):
        shopping_list = self._find_shopping_list(list_name)
        if not shopping_list:
            print("shopping list not exist")
            return
        item =  ShoppingItem(item_name)
        shopping_list.add_item(item)
        print(f"item {item_name} add to the list")

    def mark_item_as_purchsed(self,list_name,item_name):
        shopping_list = self._find_shopping_list(list_name)
        if not shopping_list:
            print("shopping list not exist")
            return
        shopping_list.mark_item_as_pur(item_name)

    def display_all_list(self):
        if not self.shopping_lists:
            print("No Shopping list available")
            return
        for shopping_list in self.shopping_lists:
            shopping_list.display_list()

    def _find_shopping_list(self,list_name):
        for shopping_list in self.shopping_lists:
            if shopping_list.list_name == list_name:
                return shopping_list
        return None






#main
app = ShoppingListApp() #Start the app
app.create_shopping_list("list1")
app.create_shopping_list("list2")
app.create_shopping_list("list3")

app.add_item_to_list("list1","milk")
app.add_item_to_list("list1","orange")
app.add_item_to_list("list1","Apple")

app.add_item_to_list("list2","ps5")
app.add_item_to_list("list2","nintendo switch 2")
app.add_item_to_list("list2","iphone 17 pro max")

app.add_item_to_list("list3","labubu")
app.add_item_to_list("list3","babrbi")
app.add_item_to_list("list3","stich")

app.mark_item_as_purchsed("list1","milk")
app.mark_item_as_purchsed("list2","nintendo switch 2")
app.mark_item_as_purchsed("list3","labubu")

app.display_all_list()

















