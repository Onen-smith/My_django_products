from turtle import Turtle
import random
import math


class Ball(Turtle):

    def __init__(self):
        super().__init__()
        self.color("yellow")
        self.shape("circle")
        self.penup()
        self.x_move = 10
        self.y_move = 10
        self.move_speed = 0.05

    def move(self):
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move
        self.goto(new_x, new_y)

    def bounce_y(self):
        self.y_move *= -1
        self.y_move += random.choice([-2, -1, 1, 2])

    def bounce_x(self):
        self.x_move *= -1
        self.move_speed *= 0.9

    def reset_position(self):
        self.goto(0, 0)
        self.move_speed = 0.1
        self.x_move = 10
        self.y_move = 10
        self.bounce_x()

    def _fix_angle(self, min_angle=15):
        """Ensure the ball never moves too vertically or too horizontally"""
        angle = abs(math.degrees(math.atan2(self.y_move, self.x_move)))
        if angle < min_angle or angle > (90 - min_angle):
            # pick a safer random angle
            new_angle = random.randint(min_angle, 90 - min_angle)
            radians = math.radians(new_angle)
            speed = (self.x_move ** 2 + self.y_move ** 2) ** 0.5
            self.x_move = math.cos(radians) * speed * (1 if self.x_move > 0 else -1)
            self.y_move = math.sin(radians) * speed * (1 if self.y_move > 0 else -1)