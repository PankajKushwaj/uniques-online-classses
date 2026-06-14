# Star Triangle
def star_triangle(rows):
    for i in range(1, rows + 1):
        print(" " * (rows - i) + "* " * i)

star_triangle(5)

# Number Pyramid
def number_pyramid(rows):
    for i in range(1, rows + 1):
        print(" " * (rows - i) + " ".join(str(j) for j in range(1, i + 1)))

number_pyramid(5)
