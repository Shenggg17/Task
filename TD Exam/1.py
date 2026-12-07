import turtle

# Setup screen background for a night scene
screen = turtle.Screen()
screen.bgcolor("midnightblue")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

# Moon (Yellow/White)
t.color("gold")
t.begin_fill()
t.penup()
t.goto(150, 150)
t.pendown()
t.circle(50)
t.end_fill()

# Stars (White)
t.color("white")
stars = [(-200, 150), (-100, 100), (0, 180), (80, 100), (230, 80)]
for x, y in stars:
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.begin_fill()
    for i in range(5):
        t.forward(20)
        t.right(144)
    t.end_fill()

# Buildings (Dark Gray with Yellow Windows)
buildings = [
    (-250, -200, 80, 150),
    (-150, -200, 100, 220),
    (-30, -200, 80, 130),
    (70, -200, 100, 190),
    (190, -200, 80, 120),
]

for x, y, w, h in buildings:
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.color("dimgray")
    t.pendown()

    t.begin_fill()
    for i in range(2):
        t.forward(w)
        t.left(90)
        t.forward(h)
        t.left(90)
    t.end_fill()

    # Windows
    t.color("khaki")
    for row in range(3):
        for col in range(2):
            t.penup()
            t.goto(x + 20 + col * 35, y + 30 + row * 40)
            t.pendown()

            t.begin_fill()
            for i in range(4):
                t.forward(15)
                t.left(90)
            t.end_fill()

# Road (Dim Gray & Yellow dashes)
t.color("dimgray")
t.penup()
t.goto(-300, -200)
t.pendown()
t.begin_fill()
t.goto(300, -200)
t.goto(300, -250)
t.goto(-300, -250)
t.end_fill()

# Road lines
t.color("yellow")
t.pensize(2)
for x in range(-280, 300, 60):
    t.penup()
    t.goto(x, -225)
    t.pendown()
    t.forward(30)

turtle.done()