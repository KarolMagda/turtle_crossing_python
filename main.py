import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600, startx=700, starty = 200)
screen.tracer(0)

tim = Player()
scoreboard = Scoreboard()
car_manager = CarManager()

screen.listen()
screen.onkey(tim.move_forward, "Up")
screen.onkey(screen.bye, "q")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    #add moving cars
    car_manager.create_car()
    car_manager.move_cars()

    for car in car_manager.all_cars:
        if tim.distance(car) <= 20:
            game_is_on = False
            scoreboard.game_over()
    
    if tim.is_at_finish_line():
        scoreboard.add_point()
        car_manager.speed_up()

    screen.update()

screen.exitonclick()