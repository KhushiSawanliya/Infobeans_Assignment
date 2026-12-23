'''An electricity board wants to calculate a customer's electricity bill based on units consumed.

Create a class ElectricityBill with the following attributes:

Consumer number

Consumer name

Units consumed

Rate per unit

Fixed charge

Create the following methods:

calculate_energy_charge() – Calculate units × rate per unit.

calculate_total_bill() – Add energy charge and fixed charge.

display_bill() – Display consumer details and bill amount.'''

class electricitybill:
    def __int__(self,name,unit,rate,charge):
        self.name = name
        self.unit = unit
        self.rate = rate
        self.charge = charge
    def calculate_energy_charge(self):
        return self.unit*self.rate

    def calculate_total_bill(self):
        return self.calculate_energy_charge() + self.charge

    def display_bill(self):
        print("Energy Charge:",self.calculate_energy_charge)
        print("Total Bill:",self.calculate_total_bill)

num = int(input("Enter Customer Number: "))
name = input("Enter Customer Name: ")
unit = int(input("Enter Units Consumed: "))
rate = int(input("Rate Per Unit: "))
charge = int(input("Enter Fixed Chaaare: "))

num = electricitybill(name,unit,rate,charge)
num.display_bill()