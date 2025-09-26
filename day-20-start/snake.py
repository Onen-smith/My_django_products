from turtle import Turtle

STARTING_POSITION = [(0, 0), (-20, 0), (-40, 0)]
MOVE_DISTANCE = 20
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0
BOUNDARY = 300


class Snake:
    def __init__(self):
        self.right_eye = Turtle("circle")
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]
        self.add_eyes()

    def create_snake(self):
        for position in STARTING_POSITION:
            self.add_segment(position)

    def add_segment(self, position):
        new_segment = Turtle("square")
        new_segment.color("dark green")
        new_segment.penup()
        new_segment.goto(position)
        self.segments.append(new_segment)

    def extend(self):
        self.add_segment(self.segments[-1].position())

    def move(self):
        for seg_num in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[seg_num - 1].xcor()
            new_y = self.segments[seg_num - 1].ycor()
            self.segments[seg_num].goto(new_x, new_y)
        self.head.forward(MOVE_DISTANCE)
        self.wrap_around()
        self.update_eyes()

    def wrap_around(self):
        x = self.head.xcor()
        y = self.head.ycor()

        if x > BOUNDARY:
            self.head.goto(-BOUNDARY, y)
        elif x < -BOUNDARY:
            self.head.goto(BOUNDARY, y)
        elif y > BOUNDARY:
            self.head.goto(x, -BOUNDARY)
        elif y < -BOUNDARY:
            self.head.goto(x, BOUNDARY)

    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)

    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)

    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)



    def add_eyes(self):

        if getattr(self, "_eyes_created", False):
            return

        # left eye
        self.left_eye = Turtle(shape="circle")
        self.left_eye.penup()
        self.left_eye.shapesize(0.2, 0.2)
        self.left_eye.color("white")
        self.left_eye.speed("fastest")
        self.left_eye.hideturtle()

        # right eye
        self.right_eye = Turtle(shape="circle")
        self.right_eye.penup()
        self.right_eye.shapesize(0.2, 0.2)
        self.right_eye.color("white")
        self.right_eye.speed("fastest")
        self.right_eye.hideturtle()

        self._eyes_created = True
        self.update_eyes()
        self.left_eye.showturtle()
        self.right_eye.showturtle()

    def update_eyes(self):

        if not getattr(self, "_eyes_created", False):
            return

        x = self.head.xcor()
        y = self.head.ycor()
        heading = self.head.heading()


        if heading == 90:  # up
            left_pos = (x - 5, y + 8)
            right_pos = (x + 5, y + 8)
        elif heading == 270:  # down
            left_pos = (x - 5, y - 8)
            right_pos = (x + 5, y - 8)
        elif heading == 180:  # left
            left_pos = (x - 8, y + 5)
            right_pos = (x - 8, y - 5)
        else:  # 0 == right
            left_pos = (x + 8, y + 5)
            right_pos = (x + 8, y - 5)


        self.left_eye.goto(left_pos)
        self.right_eye.goto(right_pos)
