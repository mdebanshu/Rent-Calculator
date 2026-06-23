## Inputs we need from user
# Total rent
# Total Eletricity consumed
# charge 
# Total food ordered
# Total number of person living in flat/hostel
## Total amount you have pay is 

rent = int(input("Enter the total house rent: "))
electricity = int(input("Enter the total electricity consumed in units: "))
persons = int(input("Enter the total number of persons living in the flat/hostel: "))
charge = int(input("Enter the charge per unit: "))
grocerries = int(input("Enter the total groceries ordered: "))
food = int(input("Enter the total food ordered: "))
total_bill = electricity * charge
total_amount = rent + total_bill + grocerries + food // persons
print("Total amount you have to pay per person is: ", total_amount)
