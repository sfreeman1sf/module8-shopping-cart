# shopping_cart.py

from dataclasses import dataclass, field

@dataclass
class ItemToPurchase:
    item_name: str = "none"
    item_price: int = 0          # use int dollars to match the assignment examples
    item_quantity: int = 0
    item_description: str = "none"

    def print_item_cost(self) -> None:
        total = self.item_price * self.item_quantity
        print(f"{self.item_name} {self.item_quantity} @ ${self.item_price} = ${total}")

    def print_item_description(self) -> None:
        print(f"{self.item_name}: {self.item_description}")


@dataclass
class ShoppingCart:
    customer_name: str = "none"
    current_date: str = "January 1, 2020"
    cart_items: list[ItemToPurchase] = field(default_factory=list)

    # Step 4 methods
    def add_item(self, item: ItemToPurchase) -> None:
        self.cart_items.append(item)

    def remove_item(self, name: str) -> None:
        for i, it in enumerate(self.cart_items):
            if it.item_name == name:
                del self.cart_items[i]
                return
        print("Item not found in cart. Nothing removed.")

    def modify_item(self, item: ItemToPurchase) -> None:
        for it in self.cart_items:
            if it.item_name == item.item_name:
                # Only update fields that are not defaults per spec
                if item.item_description != "none":
                    it.item_description = item.item_description
                if item.item_price != 0:
                    it.item_price = item.item_price
                if item.item_quantity != 0:
                    it.item_quantity = item.item_quantity
                return
        print("Item not found in cart. Nothing modified.")

    def get_num_items_in_cart(self) -> int:
        return sum(it.item_quantity for it in self.cart_items)

    def get_cost_of_cart(self) -> int:
        return sum(it.item_price * it.item_quantity for it in self.cart_items)

    def print_total(self) -> None:
        print(f"{self.customer_name}'s Shopping Cart - {self.current_date}")
        num_items = self.get_num_items_in_cart()
        print(f"Number of Items: {num_items}")

        if not self.cart_items:
            print("SHOPPING CART IS EMPTY")
        else:
            for it in self.cart_items:
                it.print_item_cost()
        print(f"Total: ${self.get_cost_of_cart()}")

    def print_descriptions(self) -> None:
        print(f"{self.customer_name}'s Shopping Cart - {self.current_date}")
        print("Item Descriptions")
        for it in self.cart_items:
            it.print_item_description()


# ---- Menu and I/O helpers ----
def _read_int(prompt: str) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            return int(raw)
        except ValueError:
            print("Please enter a whole number (e.g., 3).")

def print_menu(cart: ShoppingCart) -> None:
    MENU = (
        "MENU\n"
        "a - Add item to cart\n"
        "r - Remove item from cart\n"
        "c - Change item quantity\n"
        "i - Output items' descriptions\n"
        "o - Output shopping cart\n"
        "q - Quit"
    )

    choice = ""
    while choice != "q":
        print()
        print(MENU)
        choice = input("Choose an option:\n").strip().lower()

        if choice == "a":
            print("\nADD ITEM TO CART")
            name = input("Enter the item name:\n").strip()
            desc = input("Enter the item description:\n").strip()
            price = _read_int("Enter the item price:\n")
            qty = _read_int("Enter the item quantity:\n")
            cart.add_item(ItemToPurchase(name, price, qty, desc))

        elif choice == "r":
            print("\nREMOVE ITEM FROM CART")
            name = input("Enter name of item to remove:\n").strip()
            cart.remove_item(name)

        elif choice == "c":
            print("\nCHANGE ITEM QUANTITY")
            name = input("Enter the item name:\n").strip()
            qty = _read_int("Enter the new quantity:\n")
            # Only quantity changes; keep others default so modify_item updates just qty
            cart.modify_item(ItemToPurchase(item_name=name, item_quantity=qty))

        elif choice == "i":
            print("\nOUTPUT ITEMS' DESCRIPTIONS")
            cart.print_descriptions()

        elif choice == "o":
            print("\nOUTPUT SHOPPING CART")
            cart.print_total()

        elif choice == "q":
            # Quit: loop exits
            pass
        else:
            # Invalid -> prompt again
            continue


def main():
    # Step 7: name/date + echo
    customer_name = input("Enter customer's name:\n")
    current_date = input("Enter today's date:\n")
    print(f"Customer name: {customer_name}")
    print(f"Today's date: {current_date}\n")

    cart = ShoppingCart(customer_name, current_date)

    # Milestone 1 (Step 2 & 3) prompt for two items once (kept to satisfy requirement)
    # You can comment this block out if your grader only wants menu flow.
    print("Item 1")
    name1 = input("Enter the item name:\n")
    price1 = _read_int("Enter the item price:\n")
    qty1 = _read_int("Enter the item quantity:\n")
    cart.add_item(ItemToPurchase(name1, price1, qty1))

    print("\nItem 2")
    name2 = input("Enter the item name:\n")
    price2 = _read_int("Enter the item price:\n")
    qty2 = _read_int("Enter the item quantity:\n")
    cart.add_item(ItemToPurchase(name2, price2, qty2))

    # Show the initial TOTAL COST block to align with Step 3 example
    print("\nTOTAL COST")
    for it in cart.cart_items:
        it.print_item_cost()
    print(f"Total: ${cart.get_cost_of_cart()}\n")

    # Then continue with the interactive menu (Steps 5–10)
    print_menu(cart)


if __name__ == "__main__":
    main()
