from turtle import Screen 
from snake import Snake
import time
from food import Food
from scoreboard import Score
from gameover import Over
# setup screen
screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("snake game")
screen.tracer(0)

snake = Snake()
food= Food()
score=Score()
over=Over()

screen.listen()
screen.onkey(snake.start_up,"Up")

screen.onkey(snake.start_down,"Down")

screen.onkey(snake.start_right,"Right")

screen.onkey(snake.start_left,"Left")
game_is_on=True
while game_is_on :
    screen.update()
    time.sleep(0.1)
    snake.move()
    #detect collison with food
    if snake.head.distance(food)<15 :
        food.refresh()
        food.count_food()
        score.refresh()
        snake.grow_snake()
    #detect collison with wall
    if (snake.head.xcor()>295 or snake.head.xcor()<-295 ) or (snake.head.ycor()<-295 or snake.head.ycor()>295 ):
        over.over()
        game_is_on=False
    
    #check snake bite it self
    if snake.snake_body_collide():
        over.over()
        game_is_on=False


screen.exitonclick()
