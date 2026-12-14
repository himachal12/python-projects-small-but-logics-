from turtle import *


def f():
    safu.fd(18)

def b() :
    safu.backward(18)

def clockwise():
    safu.right(90)

def anti_clockwise():
    safu.left(90)

def clear() :
   
    safu.home()
    safu.clear()
    

    

safu = Turtle()



screen = Screen()
screen.listen()
screen.onkeypress(f, "w")
screen.onkeypress(b,"s")
screen.onkeypress(clockwise, "a")
screen.onkeypress(anti_clockwise,"d")
screen.onkeypress(clear, "c")







screen.exitonclick()