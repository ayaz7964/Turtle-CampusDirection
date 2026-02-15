# ==========================================================
# Campus Direction Program using Turtle Graphics
# Python Version: 3.10
# Map Used: CampusMap.gif
# Author: Your Name
# ==========================================================
# Description:
# This program allows the user to select directions
# between different campus buildings.
# The turtle traces the path on the campus map.
# The user can continue selecting routes until quitting.
# ==========================================================

import turtle
import sys

# -------------------------------
# Screen Setup
# -------------------------------
screen = turtle.Screen()
screen.title("Regent University Campus Directions")
screen.setup(width=1000, height=600)

# Load Background Map
screen.bgpic("CampusMap1.gif")

# -------------------------------
# Create Turtle
# -------------------------------
path = turtle.Turtle()
path.hideturtle()
path.speed(2)
path.width(4)
path.color("blue")


# -------------------------------
# Utility Functions
# -------------------------------

def reset_path():
    """Clears previous drawing and resets turtle."""
    path.clear()
    path.penup()


def draw_route(points):
    """
    Draws route based on list of coordinate points.
    points: list of (x, y) tuples
    """
    reset_path()
    path.goto(points[0])
    path.pendown()

    for point in points[1:]:
        path.goto(point)

    path.penup()


# -------------------------------
# Route Definitions
# Coordinates aligned to your map
# (You may slightly adjust if needed)
# -------------------------------

def route_classroom_to_library():
    points = [
        (-320, -110),  # Classroom (1)
        (-330,-120),
        (-200, -120),
        (-50, -120),
        (80, -120)     # Library (3)
        ,(80,-100)
    ]
    draw_route(points)


def route_library_to_student_center():
    points = [
        (45, 42),    # Student Center (7)
        (80, 42),
        (70,-40)     # Library (3)
           
    ]
    draw_route(points)


def route_student_center_to_comm_center():
    points = [
        (45, 42),     # Student Center (7)
        (115,42),
       (130, 125), # Communication Center (6)
    ]
    draw_route(points)


def route_comm_center_to_roberstonHall():
    points = [
        (130, 125),     # Communication Center (6)
         (115,42),
        (230, 42) ,
        (230,38)   # The roberston Hall (4)
    ]
    draw_route(points)


# -------------------------------
# Main Menu Loop
# -------------------------------

def main():
    while True:
        print("\n========== Campus Direction Menu ==========")
        print("1. Classroom Building to Library")
        print("2. Library to Student Center")
        print("3. Student Center to Communication Center")
        print("4. Communication Center to The roberston Hall")
        print("5. Quit")
        print("===========================================")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            route_classroom_to_library()

        elif choice == "2":
            route_library_to_student_center()

        elif choice == "3":
            route_student_center_to_comm_center()

        elif choice == "4":
            route_comm_center_to_roberstonHall()

        elif choice == "5":
            print("Exiting program...")
            # break 
            sys.exit(0)


        else:
            print("Invalid choice. Please select a valid option.")


# -------------------------------
# Run Program
# -------------------------------
main()

# Keep window open
screen.mainloop()
