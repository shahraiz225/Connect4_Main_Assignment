import pygame
import sys
import math
import connect4

# Parameters

COLOUR_OF_BOARD = (0,50,180)
DARK_COLOUR = (40, 40, 40)
COLOUR_1 = (220, 20, 60)
COLOUR_2 = (255, 215, 0)

SIZE_OF_BLUE_SQUARE = 95
SIZE_OF_CIRCLE = int(SIZE_OF_BLUE_SQUARE)/ 2 - 7)


# Using coonect 4 constants to calculate dimensions
WIDTH = connect4.COLUMN_COUNT * SIZE_OF_BLUE_SQUARE
HEIGHT = (connect4.NUMBER_OF_ROWS + 1) * SIZE_OF_BLUE_SQUARE
SIZE = (WIDTH, HEIGHT)

def update_game_screen(board, screen):
    for c in range(connect4.COLUMN_COUNT):
        for r in range(connect4.COLUMN_COUNT):

            
            pygame.draw.rect(screen, COLOUR_OF_BOARD, (c*SIZE_OF_BLUE_SQUARE, r*SIZE_OF_BLUE_SQUARE+SIZE_OF_BLUE_SQUARE, SIZE_OF_BLUE_SQUARE,SIZE_OF_BLUE_SQUARE))

            pygame.draw.circle(screen, DARK_COLOUR, (int(c*SIZE_OF_BLUE_SQUARE+SIZE_OF_BLUE_SQUARE/2), int(r*SIZE_OF_BLUE_SQUARE+SIZE_OF_BLUE_SQUARE+SIZE_OF_BLUE_SQUARE/2)), SIZE_OF_CIRCLE)

    pygame.display.update()

def start_launching_game():
    pygame.init()
    screen = pygame.display.set_mode(SIZE)
    pygame.display.set_caption("Python Assignment Connect 4 game")

    board = connect4.create_board()
    update_game_screen(board, screen)

    while True:
        for event in pygame.event.get()
            if event.tyoe == pygame.QUIT:
                sys.exit()

if__name__ == "__main__":
    start_launching_game()
