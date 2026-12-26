import random

class NumberGuessingGame:
    def __init__(self):
        self.levels={"1":(20,7),"2":(50,6),"3":(100,5)}
    def select_level(self):
        print("\nChoose Difficulty:")
        print("1. Easy")
        print("2. Medium")
        print("3. Hard")
        choice=input("Enter your choice: ")
        if choice not in self.levels:
            print("Invalid choice!")
            return None
        return self.levels[choice]
    def play(self):
        settings=self.select_level()
        if settings is None:
            return
        max_number,chances=settings
        secret_number=random.randint(1,max_number)
        print("\nGuess a number between 1 and",max_number)
        while chances>0:
            try:
                guess=int(input("\nYour guess: "))
            except ValueError:
                print("Please enter a valid number!")
                continue
            if guess<1 or guess>max_number:
                print("Number is out of range!")
                continue
            if guess==secret_number:
                print("\nCongratulations! You won!")
                return
            elif guess>secret_number:
                print("Your number is too BIG!")
            else:
                print("Your number is too SMALL!")
            chances-=1
            print("Remaining chances:",chances)
        print("\nGame Over!")
        print("Correct Number:",secret_number)
    def start(self):
        while True:
            self.play()
            answer=input("\nPlay again? (y/n): ").lower()
            if answer!="y":
                print("Goodbye!")
                break
game=NumberGuessingGame()
game.start()