from turtle import *
import random

tracer(0)
pensize(3)
color("orange", "yellow")


def stahl(sonne_radius, stahlen_laenge):
    l = random.randint(10, stahlen_laenge - sonne_radius)
    penup()
    forward(sonne_radius + 5)
    pendown()
    forward(l)
    penup()
    backward(sonne_radius + 5 + l)


def sonne(sonne_radius, stahlen_laenge, strahlen):
    penup()
    goto(0, -sonne_radius)
    setheading(0)
    pendown()
    begin_fill()
    circle(sonne_radius)
    end_fill()

    penup()
    goto(0, 0)
    winkel = 360 / strahlen
    for i in range(strahlen):
        stahl(sonne_radius, stahlen_laenge)
        left(winkel)


sonne(80, 200, 36)

hideturtle()
update()    # show the finished picture
done()
