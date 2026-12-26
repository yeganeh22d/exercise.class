import random


class ArrayProcessor:
    def __init__(self):
        self.first_array=[]
        self.second_array=[]
    def create_array(self):
        for i in range(100):
            self.first_array.append(random.randint(1,100))
    def calculate_average(self):
        for i in range(len(self.first_array)-2):
            avg=(self.first_array[i]+self.first_array[i+1]+self.first_array[i + 2])/3
            self.second_array.append(round(avg,2))
    def display(self):
        print("First Array:")
        print(self.first_array)
        print("\nSecond Array (Averages):")
        print(self.second_array)
processor=ArrayProcessor()
processor.create_array()
processor.calculate_average()
processor.display()