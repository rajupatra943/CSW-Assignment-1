
def generate_bill(item, price, quantity=1, discount=0, tax_rate=0.05):
    subtotal = price * quantity
    discount_amount = subtotal * (discount / 100)
    discounted_amount = subtotal - discount_amount
    tax_amount = discounted_amount * tax_rate
    total_amount = discounted_amount + tax_amount

    print("Item","Price","Quantity","Discount","Tax",sep="      ")
    print(item,price,quantity,discount_amount,tax_amount,sep="      ")
    

generate_bill("Laptop", 50000)
generate_bill("Laptop", 50000, quantity=2)
generate_bill("Laptop", 50000, discount=10, tax_rate=0.05)
generate_bill("Laptop", 50000, quantity=1, discount=10, tax_rate=0.05)
