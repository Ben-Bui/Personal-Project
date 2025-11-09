#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import time
import random

# ANSI color codes
BLACK_BG = "\033[40m"
WHITE = "\033[97m"
YELLOW = "\033[93m"
BOLD = "\033[1m"
RESET = "\033[0m"
CLEAR = "\033[2J\033[H"

# Terminal size
WIDTH = 80
HEIGHT = 24

# ASCII "Happy Birthday Mom" message (your stylized version)
ASCII_MESSAGE = [
    "█▄█ ▄▀▄ █▀▄ █▀▄ █▄█",
    "█▀█ █▀█ █▀▀ █▀▀ ░█",
    "🄱 🄸 🅁 🅃 🄷 🄳 🄰 🅈 ♥",
    "I wish you a very happy birthday",
    "May you always be happy, healthy, and beautiful",
    "I love you",
    "━━━━━━━ From Ben ━━━━━"
]

# ASCII flower (realistic daisy)
ASCII_FLOWER = [
"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀",
"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣶⣦⣄⠀⠀⣀⣤⣶⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀",
"⠀⠀⠀⠀⠀⠀⠀⠀⠸⢿⣿⣶⣤⡈⠻⣿⡟⢀⣾⣿⠿⠋⣁⣠⣤⣤⣤⡄⠀⠀⠀⠀",
"⠀⠀⢀⣠⣤⣤⣤⣤⣤⣈⠙⠿⣄⠘⡇⢸⡟⢁⣴⡾⠿⠛⠋⠉⠉⠁⠀⠀⠀⠀",
"⠀⠀⠀⠙⠟⠛⠛⠉⠙⠛⠛⠢⠈⣠⣤⣤⣄⠈⠁⠠⠶⠾⠿⠿⢿⣿⣿⣶⠄⠀",
"⠀⠀⣀⣴⣶⣿⡿⠟⠛⢛⣃⠀⠀⠙⠛⠛⠋⠀⠀⠐⠲⠶⣶⣶⣤⣤⡉⠁⠀⠀",
"⠀⠀⠈⠉⠛⠋⣠⣶⣿⡿⠋⣠⣴⡎⢀⣾⣶⣄⠘⢿⣶⣦⣄⠙⢿⣿⣿⣧⠀⠀",
"⠀⠀⠀⠀⢠⣾⣿⣿⡏⢀⣾⣿⣿⡇⠸⣿⣿⣿⣧⠈⢿⣿⣿⣷⡀⠀⠀⠀⠀⠀",
"⠀⠀⠀⠀⠈⠉⠉⠀⠀⢸⣿⣿⡿⠋⠀⠹⣿⣿⣿⠀⠈⠛⠛⠛⠃⠀⠀⠀⠀⠀",
"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠁⠀⠀⠀⢠⡈⠛⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀",
"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢰⣶⣄⡀⠀⣾⣿⠀⣠⣴⣦⠀⠀⠀⠀⠀⠀⠀⠀⠀",
"⠀⠀⠀⠀⠀⠀⠀⠀⢀⡀⠀⠀⠿⢿⣿⠇⢠⣿⡿⠀⠋⣁⣤⣴⣾⡇⠀⠀⠀⠀",
"⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⣿⣷⣶⣤⡈⠀⣾⠏⣠⣶⣿⣿⣿⣿⣿⠃⠀⠀⠀⠀",
"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠹⣿⣿⣿⣿⣿⡄⠉⢠⣿⣿⣿⣿⣿⠟⠃⠀⠀⠀⠀⠀",
"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠙⠛⠛⠓⠀⠘⠛⠛⠉⠉⠀⠀⠀⠀⠀⠀⠀⠀"
]

# Daisy class for animation
class Daisy:
    def __init__(self, art):
        self.art = art
        self.width = max(len(line) for line in art)
        self.x = random.randint(0, WIDTH - self.width)
        self.y = random.randint(-HEIGHT, 0)
        self.speed = random.uniform(0.1, 0.25)
        self.sway_dir = random.choice([-1, 1])
        self.sway_count = 0
        # Force all daisies to yellow
        self.colors = [YELLOW for _ in art]

    def fall(self):
        self.y += self.speed
        if self.sway_count % 3 == 0:
            self.x += self.sway_dir
            if self.x < 0 or self.x > WIDTH - self.width:
                self.sway_dir *= -1
        self.sway_count += 1
        if self.y > HEIGHT:
            self.y = random.randint(-6, 0)
            self.x = random.randint(0, WIDTH - self.width)

def draw_screen(daisies):
    print(CLEAR + BLACK_BG, end="")

    screen = [[" " for _ in range(WIDTH)] for _ in range(HEIGHT)]

    for daisy in daisies:
        for i, line in enumerate(daisy.art):
            row = int(daisy.y) + i
            if 0 <= row < HEIGHT:
                color = daisy.colors[i % len(daisy.colors)]
                for j, ch in enumerate(line):
                    col = daisy.x + j
                    if 0 <= col < WIDTH and ch != " ":
                        screen[row][col] = color + ch + RESET + BLACK_BG

    # Draw ASCII message centered
    start_y = HEIGHT // 2 - len(ASCII_MESSAGE) // 2
    for i, line in enumerate(ASCII_MESSAGE):
        start_x = (WIDTH - len(line)) // 2
        if 0 <= start_y + i < HEIGHT:
            for j, ch in enumerate(line):
                screen[start_y + i][start_x + j] = BOLD + WHITE + ch + RESET + BLACK_BG

    for row in screen:
        print("".join(row))
    sys.stdout.flush()

def main():
    # Mix of realistic daisies for animation
    daisies = [Daisy(ASCII_FLOWER) for _ in range(3)]
    start_time = time.time()
    duration = 30  # 30 seconds

    try:
        while time.time() - start_time < duration:
            for daisy in daisies:
                daisy.fall()
            draw_screen(daisies)
            time.sleep(0.12)
    except KeyboardInterrupt:
        print(RESET)
        sys.exit(0)

if __name__ == "__main__":
    main()
