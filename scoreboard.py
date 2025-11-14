from turtle import Turtle
from food import Food

class Score(Turtle):
    HIGH=0
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.goto(0, 270)   # move to top center of screen
        self.refresh()

    def refresh(self):
        self.clear()   # clear old score before writing new one
        self.write(f"Score: {Food.display(self)}", align="center", font=("Arial", 16, "normal"))

    def high_score():
        # to show high score 
        t = Turtle()
        t.penup()
        t.hideturtle()
        t.color("white")
        if Food.FOOD_COUNT > Score.HIGH:
            t.write(f"""




                    
                    """)
            