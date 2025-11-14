from turtle import Turtle
class Over(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
    def over(self):
        self.write("GAME OVER",align="center" ,font=("Arial", 16, "normal"))