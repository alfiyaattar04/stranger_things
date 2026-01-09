import turtle
import time

# __SETUP__
screen = turtle.Screen()
screen.setup(width=900, height=600)
try:
    screen.bgpic("wall.gif")
except:
    screen.bgcolor("#121212")

screen.tracer(0)

# Turtle for writing letters
writer = turtle.Turtle()
writer.hideturtle()
writer.penup()

# Turtle for lights
bulb = turtle.Turtle()
bulb.hideturtle()
bulb.penup()

# Letters for Mapping
row1 = "ABCDEFGHIJK"
row2 = "LMNOPQRSTUV"
row3 = "WXYZ"

char_positions = {}

def draw_wall_letters():
    #Row 1
    x,y = -350,100
    for char in row1:
        writer.goto(x,y)
        writer.color("#cccccc") #Dusky white color
        writer.write(char, align="center", font=("Courier", 32, "bold"))
        char_positions[char] = (x,y+60) #Bulb Position
        x += 70

    #Row 2
    x,y = -320,-20
    for char in row2:
        writer.goto(x,y)
        writer.color("#cccccc") #Dusky white color
        writer.write(char, align="center", font=("Courier", 32, "bold"))
        char_positions[char] = (x,y+60) #Bulb Position
        x += 70

    #Row 3
    x,y = -150,-140
    for char in row3:
        writer.goto(x,y)
        writer.color("#cccccc") #Dusky white color
        writer.write(char, align="center", font=("Courier", 32, "bold"))
        char_positions[char] = (x,y+60) #Bulb Position
        x += 70

def glow(char, status="on"):
    if char in char_positions:
        pos = char_positions[char]
        bulb.goto(pos)
        if status == "on":
            bulb.dot(20,'#442200') # Dark brown light Extreme outer glow
            bulb.dot(16,'#884400') # Mid glow
            bulb.dot(12,"#ffaa00") #Inner bright orange
            bulb.dot(8,"#ffff00")  #Center bright yellow
            bulb.dot(4,"#ffffee") #Dark Glass bulb

        else:
            bulb.clear()
            bulb.dot(20,"#222222") # Dark off bulb

# __MAIN PROGRAM__
draw_wall_letters()
screen.update()

msg = screen.textinput("Stranger Things", "Enter your message").upper()

if msg:
    for char in msg:
        if char in char_positions:
            glow(char, "on")
            screen.update()
            time.sleep(0.8)
            glow(char, "off")
            screen.update()
            time.sleep(0.3)

screen.mainloop()
    


        

