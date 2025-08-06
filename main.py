import turtle
import random
import time

turtle_screen = turtle.Screen()
turtle_screen.title("Catch the turtle")
turtle_screen.bgcolor("lightblue")
turtle_screen.setup(width=600, height=600)

turtle_instance = turtle.Turtle()
turtle_instance.shape("turtle")
turtle_instance.color("darkgreen")
turtle_instance.shapesize(3, 3, 1)
turtle_instance.penup()
turtle_instance.goto(0, 0)
turtle_instance.speed(5)

game_duration = 30
start_time = time.time()

turtle_skor = turtle.Turtle()
turtle_skor.hideturtle()
turtle_skor.penup()
turtle_skor.goto(0, 260)

skor = 0


def hit(x, y):
    global skor
    skor += 1
    if time.time() - start_time < game_duration:
        turtle_skor.clear()
        turtle_skor.write(f"Puan: {skor}", align="center", font=("Arial", 16, "bold"))


def hareket_ettir():
    if time.time() - start_time < game_duration:

        x = random.randint(-250, 250)
        y = random.randint(-250, 250)
        turtle_instance.goto(x, y)
        turtle_screen.ontimer(hareket_ettir, 1000)
    else:
        turtle_instance.hideturtle()
        turtle_skor.goto(0, 0)
        turtle_skor.write(f"Oyun bitti! Skorun: {skor}", align="center", font=("Arial", 20, "bold"))


turtle_instance.onclick(hit)

hareket_ettir()

turtle_screen.mainloop()

