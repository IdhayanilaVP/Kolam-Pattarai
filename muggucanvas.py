import turtle
import ctypes
import tkinter as tk

# --------------------- Helper to Center Turtle Window ---------------------
def center_turtle_window(screen, width=900, height=900):
    root = screen.getcanvas().winfo_toplevel()
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    
    x = int((screen_width - width) / 2)
    y = int((screen_height - height) / 2) + 50  # Add vertical offset
    
    root.geometry(f"{width}x{height}+{x}+{y}")

# --------------------- Muggu Canvas Drawing Functions ---------------------
def draw_square_pulliplay(dots):
    spacing = 60
    offset = (dots - 1) / 2.0 * spacing

    screen = turtle.Screen()
    screen.title("Pulli Play - Square")
    screen.bgcolor("black")
    center_turtle_window(screen)

    dot_turtle = turtle.Turtle()
    dot_turtle.hideturtle()
    dot_turtle.speed(0)
    dot_turtle.color("white")

    for i in range(dots):
        for j in range(dots):
            x = -offset + i * spacing
            y = -offset + j * spacing
            dot_turtle.penup()
            dot_turtle.goto(x, y)
            dot_turtle.dot(6, "white")

    freehand_draw(screen)

def draw_diamond_pulliplay(middle):
    spacing = 60
    rows = middle * 2 - 1
    y_offset = (rows - 1) / 2.0 * spacing

    screen = turtle.Screen()
    screen.title("Pulli Play - Diamond")
    screen.bgcolor("black")
    center_turtle_window(screen)

    dot_turtle = turtle.Turtle()
    dot_turtle.hideturtle()
    dot_turtle.speed(0)
    dot_turtle.color("white")

    for r in range(rows):
        count = 1 + r if r < middle else rows - r
        x_offset = (count - 1) / 2.0 * spacing
        y = y_offset - r * spacing
        for c in range(count):
            x = -x_offset + c * spacing
            dot_turtle.penup()
            dot_turtle.goto(x, y)
            dot_turtle.dot(6, "white")

    freehand_draw(screen)

def draw_rectangle_pulliplay(rows, cols):
    spacing = 60
    x_offset = (cols - 1) / 2.0 * spacing
    y_offset = (rows - 1) / 2.0 * spacing

    screen = turtle.Screen()
    screen.title("Pulli Play - Rectangle")
    screen.bgcolor("black")
    center_turtle_window(screen)

    dot_turtle = turtle.Turtle()
    dot_turtle.hideturtle()
    dot_turtle.speed(0)
    dot_turtle.color("white")

    for i in range(cols):
        for j in range(rows):
            x = -x_offset + i * spacing
            y = -y_offset + j * spacing
            dot_turtle.penup()
            dot_turtle.goto(x, y)
            dot_turtle.dot(6, "white")

    freehand_draw(screen)

def draw_kolam_playground():
    screen = turtle.Screen()
    screen.title("Kolam Playground")
    screen.bgcolor("black")
    center_turtle_window(screen)
    freehand_draw(screen)

# --------------------- Freehand Drawing Handler ---------------------
def freehand_draw(screen):
    pen = turtle.Turtle()
    pen.shape("circle")
    pen.color("cyan")
    pen.pensize(3)
    pen.speed(0)
    pen.penup()
    drawing = False

    def start_draw(x, y):
        nonlocal drawing
        drawing = True
        pen.penup()
        pen.goto(x, y)
        pen.pendown()

    def free_draw(x, y):
        if drawing:
            pen.ondrag(None)
            pen.goto(x, y)
            pen.ondrag(free_draw)

    def stop_draw(x, y):
        nonlocal drawing
        drawing = False
        pen.penup()

    pen.ondrag(free_draw)
    screen.onclick(start_draw, 1)
    screen.listen()
    screen.getcanvas().bind("<ButtonRelease-1>", lambda e: stop_draw(e.x, e.y))
    turtle.done()
