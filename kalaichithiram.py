import sys
import turtle
import colorsys
import time
import colorsys as cs
from turtle import *

design = sys.argv[1]   # first argument (1–5)

if design == "1":  # Spiral Rangoli
    n_outer = int(sys.argv[2])
    n_inner = int(sys.argv[3])
    circle_size = int(sys.argv[4])

    turtle.speed(0)
    turtle.bgcolor("black")

    h = 0
    for i in range(n_outer):
        for j in range(n_inner):
            c = colorsys.hsv_to_rgb(h, 1, 1)
            turtle.color(c)
            h += 0.005
            turtle.right(90)
            turtle.circle(circle_size - j * 6, 90)
            turtle.left(90)
            turtle.circle(circle_size - j * 6, 90)
            turtle.right(180)
        turtle.circle(40, 24)
    turtle.done()

elif design == "2":  # Square Circle Rangoli
    side = int(sys.argv[2])
    angle = int(sys.argv[3])
    step = int(sys.argv[4])
    layers = int(sys.argv[5])

    t = turtle.Turtle()
    s = turtle.Screen()
    s.bgcolor("black")
    t.pencolor("red")
    t.speed(100)

    c = 0
    d = 0
    while True:
        for i in range(4):
            t.forward(side)
            t.right(90)
        t.right(angle)
        c += 1
        if c >= 390 / angle:
            t.forward(step)
            c = 0
            d += 1
            if d >= layers:
                break
    t.hideturtle()
    turtle.done()
elif design == "3":#flower
    bgcolor('black')
    pensize(4)
    tracer(10)
    h = 0
    def draw(ang, n):
        circle(5+n, 60)
        left(ang)
        circle(5+n, 60)
   
    for i in range(250):
        c = cs.hsv_to_rgb(h,1,1)
        h += 0.008
        color(c)
        fillcolor('black')
        begin_fill()
        draw(90, i/2)
        end_fill()
        draw(160, i*1.2)
        penup()
        draw(0, 0)
        draw(90,i/2)
        pendown()
    done() 

elif design == "4":  # Star Rangoli
    bgcolor("black")

    colors = ["red", "purple", "blue",
        "green","orange","yellow",
    "pink","white", "skyblue","grey" ]

    for i in range(120):
        speed(10)
        pencolor(colors[i%10])
        width(i//100 + 10)
        forward(i)
        right(90)
        forward(i)
        left(45)

    done()

elif design == "5":  # Hexagon Rangoli
    turtle.speed(10)
    turtle.bgcolor("black")
    turtle.color("gold")
    turtle.pensize(5)

    for i in range(9):
        turtle.left(40)
        for j in range(8):
            turtle.forward(90)
            turtle.right(45)

    time.sleep(3)

elif design == "6":  # Circle Rangoli
    col = ["red", "yellow", "green", "purple", "pink", "white"]

    turtle.pensize(2)
    turtle.bgcolor("black")
    turtle.speed(0)

    for i in range(6):
        for c in col:
            turtle.color(c)
            turtle.circle(100)
            turtle.left(10)

    turtle.hideturtle()
    turtle.done()

