import pygame
import sys
import math
import connect4

# Parameters
# Colour of the discs and board are defined

COLOUR_OF_BOARD = (0,50,180)
DARK_COLOUR = (40, 40, 40)
COLOUR_1 = (220, 20, 60)
COLOUR_2 = (255, 215, 0)

# Dimensions in pixel
SIZE_OF_BLUE_SQUARE = 95
# Radius is kept smaller than circle to help provide a visual margin
SIZE_OF_CIRCLE = int(SIZE_OF_BLUE_SQUARE/ 2 - 7)

# Grid dimensions get defined in the board game, dynamic window gets calculated
WIDTH = connect4.COLUMN_COUNT * SIZE_OF_BLUE_SQUARE

# The area above discs gets used by adding a plus 1 to the row count 
HEIGHT = (connect4.NUMBER_OF_ROWS + 1) * SIZE_OF_BLUE_SQUARE
SIZE = (WIDTH, HEIGHT)

def update_game_screen(board, screen):
    """ Game state gets to start onto the pygame window.
    This algorithm iterates through each and every column of the game. 
    The blue boards squares get drawn as well as the red and yellow discs.
    The display gets updated and the black holes for discs get drawn.
    """


    # The grid gets set up along with the empty slots
    for c in range(connect4.COLUMN_COUNT):
        for r in range(connect4.NUMBER_OF_ROWS):
            # Accounting for the top menu bar the Y position is offset
            pygame.draw.rect(screen, COLOUR_OF_BOARD, (c*SIZE_OF_BLUE_SQUARE, r*SIZE_OF_BLUE_SQUARE+SIZE_OF_BLUE_SQUARE, SIZE_OF_BLUE_SQUARE, SIZE_OF_BLUE_SQUARE))
            # The black circle gets drawn in the squares
            pygame.draw.circle(screen, DARK_COLOUR, (int(c*SIZE_OF_BLUE_SQUARE+SIZE_OF_BLUE_SQUARE/2), int(r*SIZE_OF_BLUE_SQUARE+SIZE_OF_BLUE_SQUARE+SIZE_OF_BLUE_SQUARE/2)), SIZE_OF_CIRCLE)
    
    # 2 Discs are made for the 2 players
    # A logic board is used to iterate to find where the pieces get dropped  
    for c in range(connect4.COLUMN_COUNT):
        for r in range(connect4.NUMBER_OF_ROWS):
            if board[r][c] == connect4.PLAYER1S_TOKEN:
                pygame.draw.circle(screen, COLOUR_1, (int(c*SIZE_OF_BLUE_SQUARE+SIZE_OF_BLUE_SQUARE/2), int(r*SIZE_OF_BLUE_SQUARE+SIZE_OF_BLUE_SQUARE+SIZE_OF_BLUE_SQUARE/2)), SIZE_OF_CIRCLE)
            elif board[r][c] == connect4.PLAYER2S_TOKEN:
                pygame.draw.circle(screen, COLOUR_2, (int(c*SIZE_OF_BLUE_SQUARE+SIZE_OF_BLUE_SQUARE/2), int(r*SIZE_OF_BLUE_SQUARE+SIZE_OF_BLUE_SQUARE+SIZE_OF_BLUE_SQUARE/2)), SIZE_OF_CIRCLE)
    
    # The display gets updated
    pygame.display.update()

"""The main loop through which pygame gets initialised"""
def start_launching_game():
    
    # Various modules of pygame get initialised
    pygame.init()
    screen = pygame.display.set_mode(SIZE)
    pygame.display.set_caption("Connect 4")
    
    # Font used to display gave over messages
    my_font = pygame.font.SysFont("monospace", 75)

    # Code gets intialised from the text based connect 4 file
    board = connect4.createboard()
    game_over = False
    turn = 0
    
    # Empty board is set up
    update_game_screen(board, screen)

    # The main loop which the connect 4game uses to function 
    while not game_over:
        
        for event in pygame.event.get():
            # Tells pygame to quit connect 4 game
            if event.type == pygame.QUIT:
                sys.exit()
             
            # Movement of the mouse cursor
            # Helps provide feedback visually to help players identify where the disc can be placed 
            if event.type == pygame.MOUSEMOTION:
                
                # Rectangular bar at the top gets removed which helps delete previous frames piece  
                pygame.draw.rect(screen, DARK_COLOUR, (0,0, WIDTH, SIZE_OF_BLUE_SQUARE))
                posx = event.pos[0]
                
                # Corresponding location of the cursor against the current turn makes a disc 
                if turn == 0:
                    pygame.draw.circle(screen, COLOUR_1, (posx, int(SIZE_OF_BLUE_SQUARE/2)), SIZE_OF_CIRCLE)
                else:
                    pygame.draw.circle(screen, COLOUR_2, (posx, int(SIZE_OF_BLUE_SQUARE/2)), SIZE_OF_CIRCLE)
                pygame.display.update()
                
                
            # Mouse becomes clickable and player can interact with the game
            # Discs are drawn and get placed into their respective columns
            if event.type == pygame.MOUSEBUTTONDOWN:
                pygame.draw.rect(screen, DARK_COLOUR, (0,0, WIDTH, SIZE_OF_BLUE_SQUARE))
                
                # An Algorithm is used to convert the coordinates of the pixels to column index 
                # To show the result mouse position gets divided by the siz of the square 
                posx = event.pos[0]
                col = int(math.floor(posx/SIZE_OF_BLUE_SQUARE))
                
                # Logic of the text based game connect 4 game is used for validation purposes
                if connect4.is_valid_column(board, col):
                    row = connect4.check_lowest_row(board, col)
                    
                    # Player 1
                    if turn == 0:
                        connect4.drop_disc_inside(board, row, col, connect4.PLAYER1S_TOKEN)
                        
                        # Checks for visualising and confirming if player 1 wins
                        if connect4.winning_move(board, connect4.PLAYER1S_TOKEN):
                            label = my_font.render("Player 1 wins", 1, COLOUR_1)
                            screen.blit(label, (40,10))
                            game_over = True
                            
                    # Player 2        
                    else:
                        connect4.drop_disc_inside(board, row, col, connect4.PLAYER2S_TOKEN)
                        
                        # Win check for testing purposes
                        if connect4.winning_move(board, connect4.PLAYER2S_TOKEN):
                            label = my_font.render("Player 2 wins", 1, COLOUR_2)
                            screen.blit(label, (40,10))
                            game_over = True
                            
                    # Each time either player makes a move the the board gets populated
                    update_game_screen(board, screen)
                    
                    # Turns are switched between the two players
                    turn += 1
                    turn = turn % 2
                    
                    # When game is over after 3 second the game will quit by itself 
                    if game_over:
                        pygame.time.wait(3000)

if __name__ == "__main__":
    start_launching_game()
