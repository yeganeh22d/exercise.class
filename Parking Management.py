from datetime import datetime
import math

class Parking:
    def __init__(self):
        self.cars={}
        self.entry_price=20
        self.hour_price=10
        self.discount=0.20
    def add_car(self):
        plate=input("Enter car plate number: ")
        if plate in self.cars:
            print("This car is already in parking!")
            return
        entry_time=datetime.now()
        self.cars[plate]=entry_time
        print("\nCar registered successfully!")
        print("Plate:",plate)
        print("Entry Time:",entry_time.strftime("%Y-%m-%d %H:%M:%S"))
    def show_cars(self):
        if len(self.cars)==0:
            print("\nParking is empty!")
            return
        print("\nCars in Parking:")
        for plate,entry_time in self.cars.items():
            print("Plate:",plate)
            print("Entry Time:",entry_time)
    def calculate_price(self, entry_time, exit_time):
        duration=exit_time-entry_time
        total_seconds=duration.total_seconds()
        if total_seconds<0:
            raise ValueError("Exit time cannot be before entry time.")
        hours=math.ceil(total_seconds/3600)
        total_price=self.entry_price+(hours*self.hour_price)
        if total_seconds>8*3600:
            total_price=total_price*(1-self.discount)
        return hours, total_price
    def remove_car(self):
        plate=input("Enter car plate number: ")
        if plate not in self.cars:
            print("Car not found!")
            return
        try:
            exit_text=input("Enter exit time (YYYY-MM-DD HH:MM): ")
            exit_time=datetime.strptime(exit_text,"%Y-%m-%d %H:%M")
            entry_time=self.cars[plate]
            hours, price=self.calculate_price(entry_time,exit_time)
            del self.cars[plate]
            print("\n--------- Parking Bill ---------")
            print("Car Plate:",plate)
            print("Entry Time:",entry_time)
            print("Exit Time:",exit_time)
            print("Parking Hours:",hours)
            print("Total Price:",price,"Toman")
            if (exit_time-entry_time).total_seconds()>8*3600:
                print("Discount: 20%")
            print("--------------------------------")
        except ValueError as error:
            print("Error:",error)
    def menu(self):
        while True:
            print("\n====== PARKING SYSTEM ======")
            print("1. Add New Car")
            print("2. Remove Car")
            print("3. Show Parked Cars")
            print("4. Exit")
            choice=input("\nEnter your choice: ")
            if choice=="1":
                self.add_car()
            elif choice=="2":
                self.remove_car()
            elif choice=="3":
                self.show_cars()
            elif choice=="4":
                print("Goodbye!")
                break
            else:
                print("Invalid choice!")
parking=Parking()
parking.menu()