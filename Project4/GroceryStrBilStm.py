# Product list
products = {
    1: {"name": "Rice", "price": 60},
    2: {"name": "Wheat", "price": 45},
    3: {"name": "Sugar", "price": 50},
    4: {"name": "Milk", "price": 30},
    5: {"name": "Bread", "price": 40},
    6: {"name": "Oil", "price": 120},
    7: {"name": "Biscuits", "price": 20},
    8: {"name": "Tea", "price": 150}
}

# Cart list
cart = []


# Function to display products
def show_products():
    print("GROCERY PRODUCTS ")

    for product_id, product in products.items():
        print(
            f"{product_id}. {product['name']} - ₹{product['price']}"
        )

    print("0. Checkout")


# Function to add product to cart
def add_to_cart():
    while True:
        show_products()

        try:
            choice = int(input("\nEnter product number: "))

            if choice == 0:
                break

            if choice not in products:
                print("Invalid product number!")
                continue

            quantity = int(
                input(f"Enter quantity of {products[choice]['name']}: ")
            )

            if quantity <= 0:
                print("Quantity must be greater than 0.")
                continue

            product = products[choice]

            item = {
                "name": product["name"],
                "price": product["price"],
                "quantity": quantity,
                "total": product["price"] * quantity
            }

            cart.append(item)

            print(
                f"{quantity} x {product['name']} added to cart."
            )

        except ValueError:
            print("Please enter a valid number!")


# Function to calculate subtotal
def calculate_subtotal():
    subtotal = 0

    for item in cart:
        subtotal += item["total"]

    return subtotal


# Function to calculate discount
def calculate_discount(subtotal):
    if subtotal >= 5000:
        discount = subtotal * 0.10
    elif subtotal >= 2000:
        discount = subtotal * 0.05
    elif subtotal >= 1000:
        discount = subtotal * 0.02
    else:
        discount = 0

    return discount


# Function to generate receipt
def generate_receipt():
    if len(cart) == 0:
        print("\nCart is empty!")
        return

    subtotal = calculate_subtotal()
    discount = calculate_discount(subtotal)
    final_amount = subtotal - discount

    print("\n")
    print("=" * 50)
    print("             GROCERY STORE")
    print("                RECEIPT")
    print("=" * 50)

    print(f"{'Item':<15}{'Price':>8}{'Qty':>6}{'Total':>10}")
    print("-" * 50)

    for item in cart:
        print(
            f"{item['name']:<15}"
            f"₹{item['price']:>7}"
            f"{item['quantity']:>6}"
            f"₹{item['total']:>9}"
        )

    print("-" * 50)

    print(f"{'Subtotal':<35} ₹{subtotal:.2f}")
    print(f"{'Discount':<35} ₹{discount:.2f}")
    print(f"{'Final Amount':<35} ₹{final_amount:.2f}")

    print("=" * 50)
    print("       Thank you for shopping!")
    print("=" * 50)


# Main program
def main():

    print("=" * 50)
    print("       WELCOME TO GROCERY STORE")
    print("=" * 50)

    add_to_cart()

    generate_receipt()


# Run program
if __name__ == "__main__":
    main()
