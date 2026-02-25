from turtle import Turtle

FONT = ("Courier", 20, "normal")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.setposition(-200, 250)
        self.score = 0    
        self.print_score()
        
    def print_score(self):
        self.write(f"Level: {self.score}", align="center", font=FONT)

    def add_point(self):
        self.clear()
        self.score += 1
        self.print_score()

    def game_over(self):
        self.setposition(0,0)
        self.write("GAME OVER", align="center", font=FONT)