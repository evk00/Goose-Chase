import os
import turtle
import random
import time
import tkinter as tk

# --- File setup ---
print("Looking in:", os.getcwd())
print("Files here:", os.listdir())
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE_DIR)
print("Current working directory now:", os.getcwd())

# --- Game variables ---
score = 0
live = 3
index2 = 0
running = True
goldactive = False
goldspeed = 3

# --- Setup window ---
wn = turtle.Screen()
wn.title("Goose Chase!")
wn.bgcolor("black")
wn.setup(width=800, height=600)
wn.tracer(0)

# --- Load shapes ---
shapes = ["gooseegg.gif","goose.gif","BG.gif","grass.gif","player.gif",
          "heart.gif","greyheart.gif","cut1.gif","cut2.gif","cut3.gif",
          "cut4.gif","cut5.gif","goldegg.gif","end1.gif","end2.gif",
          "end3.gif","end4.gif", "over.gif", "start.gif"]
for s in shapes:
    wn.addshape(s)

# --- End cutscene frames ---
frames2 = ["end1.gif","end2.gif","end3.gif","end4.gif"]
endsceneSequence = turtle.Turtle()
endsceneSequence.penup()
endsceneSequence.hideturtle()
endsceneSequence.goto(0,0)

def endscene():
    global index2
    index2 = 0
    def show_frame():
        global index2
        if index2 < len(frames2):
            endsceneSequence.shape(frames2[index2])
            endsceneSequence.showturtle()
            wn.update()
            index2 += 1
            wn.ontimer(show_frame, 2000)
    show_frame()

def over():
    gameoverScreen = turtle.Turtle()
    gameoverScreen.hideturtle()
    gameoverScreen.penup()
    gameoverScreen.goto(0, 0)
    gameoverScreen.shape("over.gif")
    gameoverScreen.showturtle()  # <-- you need this to make it visible
    wn.update()


# --- Background ---
BG = turtle.Turtle()
BG.shape("BG.gif")
grass = turtle.Turtle()
grass.shape("grass.gif")

# --- Hearts ---
heart1 = turtle.Turtle()
heart1.penup()
heart1.shape("heart.gif")
heart1.goto(230,270)

heart2 = turtle.Turtle()
heart2.penup()
heart2.shape("heart.gif")
heart2.goto(290,270)

heart3 = turtle.Turtle()
heart3.penup()
heart3.shape("heart.gif")
heart3.goto(350,270)

# --- Player ---
player = turtle.Turtle()
player.speed(0)
player.penup()
player.shape("player.gif")
player.color("black")
player.goto(0,-250)
player.direction = "stop"

# --- Geese ---
geese = []
goosespeed = []

for _ in range(12):
    goose = turtle.Turtle()
    goose.speed(0)
    goose.shape("goose.gif")
    goose.color("red")
    goose.penup()
    goose.goto(random.randint(-380,380), random.randint(380,800))
    geese.append(goose)
    goosespeed.append(random.randint(2,5))

# --- Eggs ---
eggs = []
eggspeed = []

for _ in range(6):
    egg = turtle.Turtle()
    egg.speed(0)
    egg.shape("gooseegg.gif")
    egg.color("white")
    egg.penup()
    egg.goto(random.randint(-380,380), random.randint(380,800))
    eggs.append(egg)
    eggspeed.append(random.randint(2,5))

# --- Gold egg ---
gold = turtle.Turtle()
gold.shape("goldegg.gif")
gold.penup()
gold.hideturtle()

def spawn_gold_egg():
    global goldactive
    if not goldactive:
        gold.goto(random.randint(-380,380),380)
        gold.showturtle()
        goldactive = True
        print("Gold egg spawned!")
    wn.ontimer(spawn_gold_egg, 15000)

# --- Score pen ---
pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)
pen.penup()
pen.color("white")
pen.goto(-200,260)
font = ("Press Start 2P",16,"normal")
pen.write(f"Eggs: {score} Lives: {live}", align="center", font=font)

task = turtle.Turtle()
task.hideturtle()
task.penup()
task.color("white")
task.goto(-390,220)
task.write("objective: collect eggs", align="left", font=font)

# --- Player movement ---
def moveleft(): player.direction = "left"
def moveright(): player.direction = "right"
def stop(): player.direction = 0

wn.listen()
wn.onkeypress(moveleft,"Left")
wn.onkeypress(moveright,"Right")
wn.onkeyrelease(stop,"Left")
wn.onkeyrelease(stop,"Right")

# --- Game loop ---
def game_loop():
    global score, live, running, goldactive
    
    if not running:
        return
    
    wn.update()

    # Player movement
    if player.direction == "left":
        player.setx(player.xcor()-7)
    elif player.direction == "right":
        player.setx(player.xcor()+7)

    # Eggs
    for i, egg in enumerate(eggs):
        egg.sety(egg.ycor()-eggspeed[i])
        if egg.ycor() < -300:
            egg.goto(random.randint(-380,380),380)
        if egg.distance(player) < 30:
            egg.goto(random.randint(-380,380),380)
            score += 1
            pen.clear()
            pen.write(f"Eggs: {score} Lives: {live}", align="center", font=font)
            print(f"Eggs: {score}")

    # Geese
    for i, goose in enumerate(geese):
        goose.sety(goose.ycor()-goosespeed[i])
        if goose.ycor() < -300:
            goose.goto(random.randint(-380,380),380)
        if goose.distance(player) < 40:
            goose.goto(random.randint(-380,380),380)
            live -= 1
            pen.clear()
            pen.write(f"Eggs: {score} Lives: {live}", align="center", font=font)
            print(f"Lives: {live}")

            if live == 2: heart3.shape("greyheart.gif")
            if live == 1: heart2.shape("greyheart.gif")
            if live == 0:
                heart1.shape("greyheart.gif")
                running = False
                over()
                return

    # Gold egg
    if goldactive:
        gold.sety(gold.ycor()-goldspeed)
        if gold.ycor() < -300:
            gold.hideturtle()
            goldactive = False
        if gold.distance(player) < 30:
            gold.hideturtle()
            goldactive = False
            score += 1
            pen.clear()
            pen.write(f"Eggs: {score} Lives: {live}", align="center", font=font)
            running = False
            endscene()
            return

    wn.ontimer(game_loop,20)

# --- Cutscene ---
frames1 = [
    ("start.gif", " "),
    ("cut1.gif","..."),
    ("cut2.gif","*stomach rumbles*"),
    ("cut3.gif","omlette..."),
    ("cut4.gif","is it raining..?"),
    ("cut5.gif","Geese?!")
]

cutsceneSequence = turtle.Turtle()
cutsceneSequence.penup()
cutsceneSequence.goto(0,0)

cutText = turtle.Turtle()
cutText.hideturtle()
cutText.penup()
cutText.color("white")
cutText.goto(0,-265)

index = 0
def cutscene():
    global index
    if index < len(frames1):
        frame_file, frame_text = frames1[index]
        cutsceneSequence.shape(frame_file)
        cutText.clear()
        cutText.write(frame_text, align="center", font=font)
        wn.update()
        index += 1
        wn.ontimer(cutscene, 2500)
    else:
        cutsceneSequence.hideturtle()
        cutText.clear()
        game_loop()
        start_game()

def start_game():
    wn.ontimer(spawn_gold_egg,15000)

# --- Start game ---
cutscene()
wn.mainloop()
