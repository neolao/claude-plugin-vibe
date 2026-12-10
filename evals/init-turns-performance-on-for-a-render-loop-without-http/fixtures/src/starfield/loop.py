import shutil
import sys
import time

from starfield.stars import advance, project, spawn

FPS = 30


def render(stars, width, height):
    cells = [[" "] * width for _ in range(height)]
    for star in stars:
        cell = project(star, width, height)
        if cell:
            col, row = cell
            cells[row][col] = "*"
    return "\n".join("".join(line) for line in cells)


def main():
    stars = spawn(400)
    while True:
        width, height = shutil.get_terminal_size()
        stars = advance(stars, 0.02)
        sys.stdout.write("\x1b[H" + render(stars, width, height - 1))
        sys.stdout.flush()
        time.sleep(1 / FPS)
