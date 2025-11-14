from turtle import Turtle
from random import randint


class Food(Turtle) :
    FOOD_COUNT=0

    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.penup()
        self.shapesize(stretch_len=0.5,stretch_wid=0.5)
        self.color("red")
        self.speed("fastest")
        self.refresh()

    def refresh(self):
        random_x=randint(-280,280)
        random_y=randint(-280,280)
        self.goto(random_x,random_y)
    
    def count_food(self):
        Food.FOOD_COUNT+=1

    def display(self):
        return Food.FOOD_COUNT

        