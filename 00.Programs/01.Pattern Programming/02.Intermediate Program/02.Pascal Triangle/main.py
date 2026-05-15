# Print a Pascal Triangle.

def pascal_triangle(number):
    triangle = []

    for i in range(number):
        row = [1] * (i + 1)

        for j in range(1, i ):
            row[j] = triangle[i - 1][j - 1] + triangle[i - 1][j]

        triangle.append(row)
    return triangle

n = int(input("Enter a number: "))

triangle = pascal_triangle(n)

for row in triangle:
    print("".join(map(str, row)).center(n * 3))