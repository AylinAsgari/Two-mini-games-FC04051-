import turtle as tr
import random as rnd
import math
import time

tr.tracer(0)

def draw_square(lengh):
    tr.bgcolor("black")
    tr.penup()
    tr.setpos(-int(lengh / 2) + 40, -int(lengh / 2))
    tr.pendown()
    tr.pencolor("white")
    tr.pensize(3)
    for i in range(4):
        if i == 0: tr.penup()
        else: tr.pendown()
        if i % 2: tr.forward(lengh)
        else: tr.forward(lengh - 80)
        tr.left(90)
    tr.hideturtle()

lengh = 500
draw_square(lengh)
tr.update()


def make_paddle():
    pad = tr.Turtle()
    pad.penup()
    pad.shape("square")
    pad.color("azure")
    pad.shapesize(stretch_len = 4, stretch_wid = 0.5)
    pad.setpos(0, -230)
    return pad

pad = make_paddle()


def go_right():
    if pad.xcor() < (210 - 50):
        pad.forward(27)

def go_left():
    if pad.xcor() > (-210 + 50):
        pad.backward(27)

tr.onkey(go_right, "Right")
tr.onkey(go_left, "Left")
tr.listen()


brick = [] 
colors = ["cyan", "chartreuse3", "deeppink", "darkorchid1", "yellow1"]
def make_breaks(x, y, colors):
    b = tr.Turtle()
    b.penup()
    b.shape("square")
    b.shapesize(stretch_len = 2, stretch_wid = 1)
    b.color(rnd.choice(colors))
    b.setpos(x, y)
    brick.append(b)

for x in range(-158, 181, 45):
    for y in range(200, 110, -40):
        make_breaks(x, y, colors)


def make_ball():
    b = tr.Turtle()
    b.penup()
    b.shape("circle")
    b.color("azure")
    b.setpos(0, -215)
    return b

ball = make_ball()

def move_ball(Vx, Vy):
    ball.setpos((ball.xcor() + Vx), (ball.ycor() + Vy))



outlist = [0] * len(brick)

def hit_brick(x, y, score, sc):
    global Vy
    for i in range(len(brick)):
        xbr, ybr = brick[i].pos()
        dist = ((xbr - x) ** 2 + (ybr-y) ** 2) ** 0.5
        if not outlist[i] and dist < 22:
            score += 1
            sc.clear()
            sc.write(f"score: {score}", font = ("Monospace", 16, "italic"))
            brick[i].hideturtle()
            outlist[i] = 1
            Vy = -Vy
    return score

            

def hit_side(x):
    if x < -200 or x > 200:
        return True
    return False


def hit_top(y):
    if y > 240:
        return True
    return False

def bottom(x):
    if y < -245:
        return True
    return False

def hit_paddle(x, y):
    xp, yp = pad.pos()
    if (y - yp) < 18 and abs(x - xp) < 43:
        return True
    return False

V = 12
alpha = rnd.randint(30, 150)
Vx = V * math.cos(math.radians(alpha))
Vy = V * math.sin(math.radians(alpha))

score = 0
sc = tr.Turtle()
sc.penup()
sc.setpos(-215, 255)
sc.pencolor("maroon1")
sc.write(f"score: {score}", font = ("Monospace", 16, "normal"))
sc.hideturtle()

while True:
    move_ball(Vx, Vy)
    x, y = ball.pos()

    score = hit_brick(x, y, score, sc)
    
    if hit_side(x):
        Vx = -Vx
    
    if hit_top(y):
        Vy = -Vy
    
    if bottom(y):
        end = tr.Turtle()
        end.penup()
        end.setpos(-70, 0)
        end.pencolor("yellow")
        end.write("Game Over!", font = ("Arial", 22, "bold"))
        end.hideturtle()
        move_ball(0, -100)
        break

    if hit_paddle(x, y):
        V += 2
        alpha = rnd.randint(30, 150)
        Vx = V * math.cos(math.radians(alpha))
        Vy = V * math.sin(math.radians(alpha))
            
    time.sleep(0.1)
    tr.update()
    

tr.tracer(1)
tr.update()
tr.mainloop()