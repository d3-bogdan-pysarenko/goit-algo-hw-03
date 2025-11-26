import turtle

def koch(length, level):
    """
    Draw 1 Coch curve where lenght - lenght of curve, level - level of recursion
    """
    if level == 0:
        turtle.forward(length)
    else:
        length /= 3
        koch(length, level - 1)
        turtle.left(60)
        koch(length, level - 1)
        turtle.right(120)
        koch(length, level - 1)
        turtle.left(60)
        koch(length, level - 1)

def koch_snowflake(length, level):
    """Draws Snoflake with Koch curves"""
    for _ in range(3):
        koch(length, level)
        turtle.right(120)

def main():
    try:
        level = int(input("Please provide recursion value (ex: 0, 1, 2, 3, etc): "))
    
        turtle.speed(0)
        turtle.penup()
        turtle.goto(-200, 100)
        turtle.pendown()

        koch_snowflake(400, level)

        turtle.hideturtle()
        turtle.done()
    except ValueError:
        print('Only Integers allowed. Try again with valid integer')

   

if __name__ == "__main__":
    main()
