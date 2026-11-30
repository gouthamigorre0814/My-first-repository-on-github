# Inputs we need from the user
# Total Rent
# Total food ordered for snacking
# Electricity units spent
# Charge per unit

# Output
# Total amount you've to pay is

rent = int(input("Enter your hostel/flat rent = "))
food = int(input("Enter the amount of foood ordered = "))
electricity_spend = int(input("Enter the total electricity spent = "))
charge_per_unit = int(input("Enter charge per unit = "))
persons = int(input("Enter the number of persons living in the flat/room = "))

total_bill = electricity_spend * charge_per_unit

output = (food + rent + total_bill) // persons

print("Each person will pay = ", output)
