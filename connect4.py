import numpy as np
import os

# Connect 4 Parameters
NUMBER_OF_ROWS = 6
COLUMN_COUNT = 7
PLAYER1S_TOKEN = 1
PLAYER2S_TOKEN = 2

# Utility functions
def createboard():
   """ Createboard function helps create a matrix with 6 rows and 7 columns """
   board = np.zeros((NUMBER_OF_ROWS, COLUMN_COUNT))
   return board

def is_valid_column(board, column):
   """ is_valid_column will check and see if the top row of a particular column is empty or not"""
    return board[0][column] == 0

def check_lowest_row(game_board, column_targeted):
    """ This function checks the lowest spot in an empty column.
    This function uses an algorithin that looks backwardstarting from bottom to top row. 
    The first empty slot is where the piece will end up
    """
   
    for row_index in range(NUMBER_OF_ROWS - 1, -1, -1):
        if game_board[row_index][column_targeted] == 0:
            return row_index
    return -1

def printing_board_game(game_board):
    """ This function printing_board_game helps shows the current setup of the board for a user. 
    It utilises numpy array rows which will get changed to readable characters for example X and 0
    Finally a grid structure is made by adding formatting
    """
    print("\n 1 2 3 4 5 6 7")
    print("-" * 15)
   
    for row in game_board:
        row_str = "|"
        for cell in row:
            if cell == PLAYER1S_TOKEN:
                row_str += "X|"
            elif cell == PLAYER2S_TOKEN:
                row_str += "O|"
            else:
                row_str += " |"
        print(row_str)
    print("-" * 15)
   
def drop_disc_inside(game_board, row_index, index_of_column, id_of_piece):
    """ This function drop_disc_inside updates board array with token of the player """
    game_board[row_index][index_of_column] = id_of_piece


def draw_check(game_board):
    """ This function drop_check will check if board is full and
    if the condition of is met will return true when no possible moves left"""
    return not any(is_valid_column(game_board, c) for c in range(COLUMN_COUNT))

 # Logic for win checking

def winning_move(game_board, id_of_piece):
    """ This function helps complete requirements for
    horizontal,vertical and diagonal win checks.  """
     
     # Vertical checking
     # For vertical checking rows 3-5 dont neeed to be checked, only rows 0-2 need to be checked since there is not enough space for consequtive 4 in a row.

    for c in range(COLUMN_COUNT):
        for r in range(NUMBER_OF_ROWS - 3):
            if (game_board[r][c] == id_of_piece and game_board[r+1][c] == id_of_piece and 
                game_board[r+2][c] == id_of_piece and game_board[r+3][c] == id_of_piece):
                return True
                   
    # Positive diagonal slope checking
    # The positive diagonal checking happens up and right 
    for c in range(COLUMN_COUNT - 3):
        for r in range(NUMBER_OF_ROWS - 3):
            if (game_board[r][c] == id_of_piece and game_board[r+1][c+1] == id_of_piece and 
                game_board[r+2][c+2] == id_of_piece and game_board[r+3][c+3] == id_of_piece):
                return True
            
    # Horizontal checking
    # Rows 4-6 dont need to be checked since the space to the right is limited, rows 0-3 are checked
    for c in range(COLUMN_COUNT - 3):
        for r in range(NUMBER_OF_ROWS):
            if (game_board[r][c] == id_of_piece and game_board[r][c+1] == id_of_piece and 
                game_board[r][c+2] == id_of_piece and game_board[r][c+3] == id_of_piece):
                return True
    
            
    #  Negative diagonal slope checking
    #  The negative diagonal slope checking going down and to the right. A loop happens at row 3 to prevent out of bound issues.
    
    for c in range(COLUMN_COUNT - 3):
        for r in range(3, NUMBER_OF_ROWS):
            if (game_board[r][c] == id_of_piece and game_board[r-1][c+1] == id_of_piece and 
                game_board[r-2][c+2] == id_of_piece and game_board[r-3][c+3] == id_of_piece):
                return True               

    
    return False

# Export and Save function
   
def save_game(board):
    """ """
    try:
        np.savetxt("connect4_save.txt", board, fmt='%d')
        print(f"\n Saved to: {os.path.abspath('connect4_save.txt')}")
        print("\nConnect 4 game has been saved successfully!")
    except:
        print("\nAn error occured while saving game.")
       
def load_game():
    try:
        return np.loadtxt("connect4_save.txt", dtype=int)
    except:
        print("\nSave file not found. Starting new game.")
        return createboard()   


def start_playing_game():
    """ Logic behind the connect 4 game"""

    print("Would you like to load the saved game? (yes/no)")
    load_choice = input("Type 'yes' to load: ")
    
    if load_choice.lower() == 'yes':
        game_board = load_game()
    else:
        game_board = createboard()
        
    has_game_ended = False
    turn = 0

    printing_board_game(game_board)

    while not has_game_ended:
        if turn == 0:
            current_token = PLAYER1S_TOKEN
            player_label = "Player 1 (X)"
        else:
            current_token = PLAYER2S_TOKEN
            player_label = "Player 2 (O)"
        
        valid_input = False
        col = -1
        while not valid_input:
      
            try:
                user_input = input(f"{player_label}, choose column (1-7), 'S' for Save or 'Q' for Quit ")
               
                if user_input.lower() == 's':
                    save_game(game_board)
                    printing_board_game(game_board)
                    continue

                if user_input.lower() == 'q':
                    print("Exiting game.")
                    return
                
                col = int(user_input) - 1
               

                if not (0 <= col < COLUMN_COUNT):
                    print("The number you choose is not possible. Please choose any number between 1-7.")
                elif not is_valid_column(game_board, col):
                    print("The column is full, you have to choose another column.")
                else:
                    valid_input = True
                   
            except ValueError:
                print("You are only allowed to use whole numbers, 'S' or 'Q' ")

        
        row = check_lowest_row(game_board, col)
       
        drop_disc_inside(game_board, row, col, current_token)
        printing_board_game(game_board)

       
        if winning_move(game_board, current_token):
            print(f"Good job, you have won {player_label} wins!!")
            has_game_ended = True
           
        elif draw_check(game_board):
            print("I am sorry! Its a draw")
            has_game_ended = True
        
        turn += 1
        turn = turn % 2

# Start of testing

def run_tests():
    print("Checks are being run", end=" ")
    
    
    board_test = createboard()
    assert board_test.shape == (NUMBER_OF_ROWS, COLUMN_COUNT), "Error, The board size is not properly matched."
    assert board_test.sum() == 0, "Error, the new board is not empty."

    
    assert is_valid_column(board_test, 3) == True, "Error: Empty column should be valid."
    board_test[0][3] = 1 
    assert is_valid_column(board_test, 3) == False, "Error: Full column should be invalid."

    
    sim_board = createboard()
    TEST_COL = 3
    
    
    assert check_lowest_row(sim_board, TEST_COL) == (NUMBER_OF_ROWS - 1), "Error: Problem occured Gravity has failed on an empty column."
    
   
    sim_board[NUMBER_OF_ROWS - 1][TEST_COL] = PLAYER1S_TOKEN
    
    assert check_lowest_row(sim_board, TEST_COL) == (NUMBER_OF_ROWS - 2), "Error: Problem occured Gravity could not stack"

    print("Successfull")

# Start

if __name__ == "__main__":
    
    run_tests()
    
    print("Test have been succesfull, game will start shortly")
    start_playing_game()
