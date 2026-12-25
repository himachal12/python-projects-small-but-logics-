from turtle import *
starting_position = [(0,0) , (-20,0) , (-40,0)]
move_distance = 20
class Snake() :
    
    

    def __init__(self):
        
        self.segments = []
        for position in starting_position :
            self.add_segment(position)
    def add_segment(self,position) :
        self.new_segment = Turtle()
        self.new_segment.penup()
        self.new_segment.shape("square")
        self.new_segment.color("white")
        self.new_segment.goto(position)
        self.segments.append(self.new_segment)

    def extend (self) :
        self.add_segment(self.segments[-1].position())

    

    def move(self):
        for seg in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[seg - 1].xcor()
            new_y = self.segments[seg - 1].ycor()
            self.segments[seg].goto(new_x, new_y)

        self.segments[0].forward(move_distance)


    def up (self) :
        if self.segments[0].heading() != 270 :
            self.segments[0].setheading(90)
       

    def down(self):
        if self.segments[0].heading() != 90 :
            self.segments[0].setheading(270)


    def move_right(self) :
        if self.segments[0].heading() != 180:
            self.segments[0].setheading(0)
       

    def move_left(self) :
        if self.segments[0].heading() != 0 :
            self.segments[0].setheading(180)
       

    def reset_snake(self) :
        for seg in self.segments :
            seg.goto(1000,1000)

        self.segments.clear()
        
        for position in starting_position :
            self.add_segment(position)

   




