from turtle import Turtle


class Scoreboard(Turtle):

    def __init__(self, left_name="Player 1", right_name="Player 2"):
        super().__init__()
        self.color("orange")
        self.penup()
        self.hideturtle()
        self.l_score = 0
        self.r_score = 0
        self.left_name = left_name
        self.right_name = right_name
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.goto(-100, 200)
        self.write(f"{self.left_name}: {self.l_score}", align="center", font=("Courier", 20, "normal"))
        self.goto(100, 200)
        self.write(f"{self.right_name}: {self.r_score}", align="center", font=("Courier", 20, "normal"))

    def l_point(self):
        self.l_score += 1
        self.update_scoreboard()

    def r_point(self):
        self.r_score += 1
        self.update_scoreboard()
