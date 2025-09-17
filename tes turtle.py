import turtle as t


radius = min(200, 200, 300, 50)
t.begin_fill()
t.fillcolor("orange")
t.circle(radius, 45)
t.left(90)
t.forward(radius)
t.goto(0,0)
t.end_fill()
t.exitonclick()