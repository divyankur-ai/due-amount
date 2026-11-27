def amount(total_bill, amount_paid):
    return amount(total_bill - amount_paid)

total_bill = 2.50
amount_paid = 4.00

calculate = amount_paid - total_bill
print(f"amount return by shopkeeper: $", calculate)
