cart = []
def add_item(item):
    cart.append(item)

def remove_item(item):
    if item in cart:
        cart. remove(item)

def show_cart():
    print(sorted(cart))
add_item("Milk")
add_item("Bread")
add_item("Egg")

remove_item("Bread")

show_cart()