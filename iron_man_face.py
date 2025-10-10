# importing the turtle module
import turtle
# definition the main parts
face_one = [
        [(-40, 120), (-70, 260), (-130, 230), (-170, 200),
         (-170, 100), (-160, 40),(-170, 10), (-150, -10),
         (-140, 10), (-40, -20), (0, -20)],

        [(0, -20), (40, -20), (140, 10), (150, -10),
         (170, 10), (160, 40),(170, 100), (170, 200),
         (130, 230), (70, 260), (40, 120), (0, 120)]
        ]


face_two = [
        [
            (-40, -30), (-50, -40), (-100, -46), (-130, -40),
            (-176, 0), (-186, -30), (-186, -40), (-120, -170),
            (-110, -210), (-80, -230), (-64, -210), (0, -210),
        ],

        [
            (0, -210), (64, -210), (80, -230), (110, -210),
            (120, -170), (186, -40), (186, -30), (176, 0),
            (130, -40), (100, -46), (50, -40), (40, -30), (0, -30)
        ]
    ]


face_three = [
        [
            (-60, -220), (-80, -240), (-110, -220), (-120, -250),
            (-90, -280), (-60, -260), (-30, -260), (-20, -250),
            (0, -250)
        ],
        [
            (0, -250), (20, -250), (30, -260), (60, -260),
            (90, -280), (120, -250), (110, -220), (80, -240),
            (60, -220), (0, -220)
        ]
    ]

# hide the curser
turtle.hideturtle()
# blue code #4863A0
# red code #fab104
# set the background color
turtle.bgcolor("red")

# set the window size, width and height in pixels
turtle.setup(500, 600)

# define starting coordinates for the faces
face_one_start = (0, 120)

face_two_start = (0, -30)

face_three_start = (0, -220)

# set the drawing speed
turtle.speed(1)

# function to draw each part in the face
def draw_face(face_details_list, start_point):
    # function make the pen not draw or left it from the page
    turtle.penup()
    # function move the pen in start point
    turtle.goto(start_point)
    # function make the pen draw or down it in page
    turtle.pendown()
    # function specified the color of drawing
    turtle.color("#fab104")
    # function make pen start draw or fill
    turtle.begin_fill()
    # loop make the pen move in the coordinates in the faces index 0
    for i in range(len(face_details_list[0])):
        x, y = face_details_list[0][i]
        turtle.goto(x, y)
    # loop make the pen move in the coordinates in the faces index 1
    for i in range(len(face_details_list[1])):
        x, y = face_details_list[1][i]
        turtle.goto(x, y)
    # function make the pen end fill and fill the shape
    turtle.end_fill()

# draw the first part of face
draw_face(face_one, face_one_start)
# draw the second part of face
draw_face(face_two, face_two_start)
# draw the third part of face
draw_face(face_three, face_three_start)

