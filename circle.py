import turtle

t = turtle.Turtle()
t.speed(3)
t.pensize(3)

# วงกลมที่ 1
t.pencolor("red")
t.circle(50)

# วงกลมที่ 2
t.penup()
t.goto(60, 0)
t.pendown()
t.pencolor("blue")
t.circle(50)

# วงกลมที่ 3
t.penup()
t.goto(30, -50)
t.pendown()
t.pencolor("green")
t.circle(50)

turtle.done()
