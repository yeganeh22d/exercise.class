import random
import os
import time
import msvcrt

class SnakeGame:
    def __init__(self):
        self.width=20
        self.height=10
        self.snake=[(5,5),(4,5),(3,5)]
        self.direction="d"
        self.food=self.create_food()
        self.score=0
        self.game_over=False
    def create_food(self):
        while True:
            food=(random.randint(1,self.width-2),random.randint(1,self.height-2))
            if food not in self.snake:
                return food
    def draw(self):
        os.system("cls")
        print("Score:",self.score)
        for y in range(self.height):
            for x in range(self.width):
                position=(x,y)
                if x==0 or x==self.width - 1:
                    print("#",end="")
                elif y==0 or y==self.height - 1:
                    print("#",end="")
                elif position==self.snake[0]:
                    print("O",end="")
                elif position in self.snake:
                    print("o",end="")
                elif position==self.food:
                    print("*", end="")
                else:
                    print(" ",end="")
            print()
        print("\nW: Up | S: Down | A: Left | D: Right")
    def get_input(self):
        if msvcrt.kbhit():
            key=msvcrt.getch().decode("utf-8").lower()
            if key in ["w","a","s","d"]:
                opposite={"w":"s","s":"w","a":"d","d":"a"}
                if key!=opposite[self.direction]:
                    self.direction=key
    def move(self):
        x,y=self.snake[0]
        if self.direction=="w":
            y-=1
        elif self.direction=="s":
            y+=1
        elif self.direction=="a":
            x-=1
        elif self.direction=="d":
            x+=1
        new_head=(x,y)
        if (x==0 or x==self.width-1 or
                y==0 or y==self.height-1):
            self.game_over=True
            return
        eating=new_head==self.food
        body=self.snake if eating else self.snake[:-1]
        if new_head in body:
            self.game_over=True
            return
        self.snake.insert(0,new_head)
        if eating:
            self.score+=10
            self.food=self.create_food()
        else:
            self.snake.pop()
    def play(self):
        while not self.game_over:
            self.draw()
            self.get_input()
            self.move()
            time.sleep(0.2)
        self.draw()
        print("\nGAME OVER!")
        print("Final Score:",self.score)
while True:
    game=SnakeGame()
    game.play()
    answer=input("\nPlay again? (y/n): ").lower()
    if answer!="y":
        break