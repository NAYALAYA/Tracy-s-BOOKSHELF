# star imports everything
from turtle import *




shape("turtle")
pensize(3)
speed(15)

print(pos())


bgcolor("#A1867F")

# title
color("#F2EDEB")
penup()
goto(-300, 300)
pendown()
write("Tracy's Book Shelf!! (≧◡≦)", font=("Courier", 30, "bold"))


# book shelf-back


penup()
goto(-250, 255)
forward(30)
pendown()


color("#4A2511")
begin_fill()
for i in range(2):
    forward(500)
    right(90)
    forward(600)
    right(90)
end_fill()


# Book shelf details--rectangles/round sjhfo


penup()
goto(-250, 255)
forward(30)
pensize(10)
color("#231709")
pendown()

for i in range(2):
    forward(500)
    right(90)
    forward(600)
    right(90)

# writing dictbooks

books = {
    "The Westing Game" : "Ellen Raskin",
    "Doll Bones" : "Hobby Black",
    "FNAF: #1: Into the Pit" : "Scott Cawthon",
    "The Outsiders" : "S.E. Hinton",
    "Of Mice and Men" : "John Steinbeck",
    "Goosebumps" : "R.L. Stine",
    "Everything Everything" : "Nicola Yoon",
    "Solo" : "Kwame Alexander"
}

# drawing the books on the shelf

x = -180

y = 230

rect_width = 140

rect_hight = 140

itume = 0

pensize(1)
penup()

for i in range(8):
   # draw one rectangle
    begin_fill()
    goto(x, y)
    for i in range(2):
        pendown()
        forward(rect_width)
        right(90)
        forward(rect_hight)
        right(90)
        penup()
    end_fill()
    x += 140
    itume += 1
    if itume % 3 == 0:
      x = -180
      y -= 170
    else:
       x += 10




''''''
# color("#700C0C")

# start_x = -170
# start_y = 230

# x = -170

# y = 230

# bouk = 0

# pensize(1)
# penup()
# goto(x, y)

# begin_fill()
# for i in range(2):
#     pendown()
#     forward(112)
#     right(90)
#     forward(140)
#     right(90)
#     penup()
# end_fill()

# ''''''

# color("#BB0000")
# x += 130
# goto(x, y)

# begin_fill()
# for i in range(2):
#     pendown()
#     forward(112)
#     right(90)
#     forward(140)
#     right(90)
#     penup()
# end_fill()

# ''''''

# color("#C45F00")

# x += 150
# goto(x, y)

# begin_fill()
# for i in range(2):
#     pendown()
#     forward(120)
#     right(90)
#     forward(140)
#     right(90)
#     penup()
# end_fill()

# ''''''

# color("#C7A900")

# x = -170
# y = 70
# goto(x, y)

# begin_fill()
# for i in range(2):
#     pendown()
#     forward(112)
#     right(90)
#     forward(140)
#     right(90)
#     penup()
# end_fill()

# ''''''

# color("#829100")
# x += 130
# goto(x, y)

# begin_fill()
# for i in range(2):
#     pendown()
#     forward(110)
#     right(90)
#     forward(140)
#     right(90)
#     penup()
# end_fill()

# ''''''

# color("#169B05")

# x += 140
# goto(x, y)

# begin_fill()
# for i in range(2):
#     pendown()
#     forward(109)
#     right(90)
#     forward(140)
#     right(90)
#     penup()
# end_fill()

# ''''''

# color("#026583")

# x = -170
# y = -90
# goto(x, y)

# begin_fill()
# for i in range(2):
#     pendown()
#     forward(122)
#     right(90)
#     forward(140)
#     right(90)
#     penup()
# end_fill()

# ''''''

# color("#3D008D")

# x += 140
# goto(x, y)

# begin_fill()
# for i in range(2):
#     pendown()
#     forward(106)
#     right(90)
#     forward(140)
#     right(90)
#     penup()
# end_fill()
''''''

# show the book titles on the books

color("#F2EDEB")

x = -167
y = 158

iteM = 0

for index, (name, author) in enumerate(books.items()):
    penup()
    goto(x, y)
    write(f"   {name}\n   {author}", font = ("Courtier", 8, "bold"))
    iteM += 1

    if iteM % 3 == 0:
      x = -170 
      y -= 170
    else:
       x += 142


hideturtle()
#keeps the window open
done()