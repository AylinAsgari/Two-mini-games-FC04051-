import turtle as tr
import time
import random as rnd

save_dir = "r"

def near(snake, f, p):
    dis = (snake.xcor() - f.xcor()) ** 2 + (snake.ycor() - f.ycor()) ** 2
    dis = dis ** 0.5
    if dis <= p:
        return True
    return False

def draw_square(x, y, len):
    tr.tracer(0)
    tr.penup()
    tr.setpos(x, y)
    tr.pendown()
    for i in range(4):
        tr.forward(len * 2)
        tr.left(90)
    tr.update()
    tr.tracer(1)

draw_square(-304, -304, 304)

def move():
    if len(snake) < 2:
        return 
    for i in range(len(snake) - 1, 0, -1):
        snake[i].setpos(snake[i - 1].xcor(), snake[i - 1].ycor())

def go_right():
    global save_dir
    if save_dir != "l":
        snake[0].setheading(0)
        save_dir = "r"

def go_left():
    global save_dir
    if save_dir != "r":
        snake[0].setheading(180)
        save_dir = "l"

def go_down():
    global save_dir
    if save_dir != "u":
        snake[0].setheading(270)
        save_dir = "d"

def go_up():
    global save_dir
    if save_dir != "d":
        snake[0].setheading(90)
        save_dir = "u"

def make_food():
    f = tr.Turtle()
    x, y = rnd.randint(-298, 298), rnd.randint(-298, 298)

    f.penup()
    f.setpos(x, y)
    f.shape("circle")
    f.color("green")
    return f

f = [0]
f[0] = make_food()

tr.onkey(go_down, "Down")
tr.onkey(go_up, "Up")
tr.onkey(go_right, "Right")
tr.onkey(go_left, "Left")

snake = []
def make_snake(x, y):
    sn = tr.Turtle()
    sn.shape("square")
    sn.color("red")
    sn.penup()

    w = 10 # for distance with source
    if save_dir == "u": sn.setpos(x, y - w)
    if save_dir == "d": sn.setpos(x, y + w)
    if save_dir == "r": sn.setpos(x - w, y)
    if save_dir == "l": sn.setpos(x + w, y)

    snake.append(sn)

make_snake(0, 0)

tr.listen()
tr.tracer(0)

while True:
    x, y = snake[0].xcor(), snake[0].ycor()
    if abs(x - 304) <= 4 or abs(x + 304) <= 4 or abs(y - 304) <= 4 or abs(y + 304) <= 4:
        for i in range(len(snake)):
            snake[i].hideturtle()
        tr.bgpic("gameover.png")
        break

    if near(snake[0], f[0], 14):
        f[0].hideturtle()
        f.pop()
        print(len(f))
        f = [0]
        f[0] = make_food()
        make_snake(x, y)
    snake[0].forward(7)
    move()

    if len(snake) > 3:
        for i in range(2, len(snake)):
            if near(snake[0], snake[i], 6):
                for i in range(len(snake)):
                    snake[i].hideturtle()
                tr.bgpic("gameover.png")
                f[0].hideturtle()


    tr.update()

    time.sleep(0.1)

tr.mainloop()