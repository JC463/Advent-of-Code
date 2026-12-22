from pathlib import Path
grid = []
input_path = Path(__file__).with_name("day3input.txt")

#Split into an arry
with input_path.open() as file:
    lines = [line.strip() for line in file]
    for line in lines:
        l = list(line)
        grid.append(l)

# Count squares by treating each pair of # cells as a possible side.
points = {
    (row, col)
    for row, line in enumerate(grid)
    for col, cell in enumerate(line)
    if cell == '#'
}
squares = set()

for row, col in points:
    for next_row, next_col in points:
        row_delta = next_row - row
        col_delta = next_col - col
        if row_delta == 0 and col_delta == 0:
            continue

        # Rotate the side vector by 90 degrees to find the other two corners.
        perpendicular = (col_delta, -row_delta)
        third_corner = (row + perpendicular[0], col + perpendicular[1])
        fourth_corner = (
            next_row + perpendicular[0],
            next_col + perpendicular[1],
        )

        if third_corner in points and fourth_corner in points:
            squares.add(
                tuple(
                    sorted(
                        (
                            (row, col),
                            (next_row, next_col),
                            third_corner,
                            fourth_corner,
                        )
                    )
                )
            )

print(len(squares))