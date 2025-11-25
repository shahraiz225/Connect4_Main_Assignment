import numpy as np
import os

# Connect 4 Parameters
NUMBER_OF_ROWS = 6
COLUMN_COUNT = 7
PLAYER1S_TOKEN = 1
PLAYER2S_TOKEN = 2

# Connect 4 board gets created
def createboard():
   """ An empty board is first created and then returned
   Createboard function helps create a matrix with 6 rows and 7 columns. 
   The board is represented by 2 d numpy array.
   """
   board = np.zeros((NUMBER_OF_ROWS, COLUMN_COUNT))
   return board
   
# Validity check for column
def is_valid_column(board, column):
    """ It will check and see if the top row of a particular column is empty or not
    The column will only be valid if row 0 which is top most row is empty.
    This will prevent issues of players placing a disc in an occupied column"""
    return board[0][column] == 0

# Gravity simulation to look for lowest empty row
def check_lowest_row(game_board, column_targeted):
    """  Checks the lowest spot in an empty column.
    This function uses an algorithm starting from bottom to top row, 
    it keeps moving until empty cell is found. 
    """

    # Bottom to top row iteration  
    for row_index in range(NUMBER_OF_ROWS - 1, -1, -1):
        if game_board[row_index][column_targeted] == 0:
           # Empty slot is where disc will end up
            return row_index
    # Column is full when slot is empty       
    return -1
   
# Connect 4 text-based display for board
def printing_board_game(game_board):
    """ This function printing_board_game helps shows the current setup of the board for a user.
    Empty cell is always zero whereas player 1 is '1' and player 2 is '2'
    Function will print one to seven as well as rows and columns with x and o.
    """
    print("\n 1 2 3 4 5 6 7")
    print("-" * 15)
   
    for row in game_board:
        row_str = "|"
        for cell in row:
            if cell == PLAYER1S_TOKEN: # Marker for player 1
                row_str += "X|"
            elif cell == PLAYER2S_TOKEN: # Marker for player 2
                row_str += "O|"
            else:
                row_str += " |" # Empty
        print(row_str)
    print("-" * 15)
   
# Disc gets placed   
def drop_disc_inside(game_board, row_index, index_of_column, id_of_piece):
    """ This function drop_disc_inside updates board array with token of the player, board get mutation
    directly. Two functions is_valid_column and check_lowest_row validate column and 
    find row index respctively"""
    game_board[row_index][index_of_column] = id_of_piece

# Draw check
def draw_check(game_board):
    """ This function drop_check will check if board is full and
    if the condition of is met will return true when no possible moves left. A draw will occur if
    conditions are met, is_valid_column gets used again. Every cell does not get scanned"""

   # if any column is valid then no draw occurs whereas if none are valid then board is full
    return not any(is_valid_column(game_board, c) for c in range(COLUMN_COUNT))

 # Logic for win checking

def winning_move(game_board, id_of_piece):
    """ Player is checked first to see if they have won the game
    this function helps complete requirements for
    horizontal, vertical and diagonal win checks. Out-of-bound errors are prevented by choosing
    specific loop ranges
    """
     
     # Vertical checking
     # For vertical checking rows 3-5 dont neeed to be checked, only rows 0-2 need to be checked since there is not enough space for consequtive 4 in a row.

    for c in range(COLUMN_COUNT):
        for r in range(NUMBER_OF_ROWS - 3):
           # Four cells starting from (r, c)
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
           # Four cell are checked in a horizontal line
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
    """
    The connect 4 game board gets saved to txt file,
    Numpy savetxt is used which will be used in load_game to load game.
    There are try/except blocks to make sure game does not crash because of file errors"""
    try:
        np.savetxt("connect4_save.txt", board, fmt='%d')
        print(f"\n Saved to: {os.path.abspath('connect4_save.txt')}")
        print("\nConnect 4 game has been saved successfully!")
    except:
        print("\nAn error occured while saving game.")
       
       
def load_game():
    """ 
    Game file saved is loaded, if the file does not exist then load fails with prompt
    file not found. If file exists then saved board is returned
    """ 
    try:
        return np.loadtxt("connect4_save.txt", dtype=int)
    except:
        print("\nSave file not found. Starting new game.")
        return createboard()   
       

# Main loop for connect 4 text game
def start_playing_game():
    """ Logic behind control loop for connect 4 game. Player are asked if want to load a game, 
    alternate turns between 2 players as well as updating the display after each move.
    Win is checked as well as conditions for draw, game is automatically exited when match is over.
    """

   # Players are asked if they want to play from saved file
    print("Would you like to load the saved game? (yes/no)")
    load_choice = input("Type 'yes' to load: ")
    
    if load_choice.lower() == 'yes':
       # game will begin to load
        game_board = load_game()
    else:
       # New board is created 
        game_board = createboard()
        
    has_game_ended = False
    turn = 0

    # Board gets printed and displayed   
    printing_board_game(game_board)

    # Start of the main loop of game which is 3 options win, lose or draw
    while not has_game_ended:
        # Determines which player gets to play for that move
        if turn == 0:
            current_token = PLAYER1S_TOKEN
            player_label = "Player 1 (X)"
        else:
            current_token = PLAYER2S_TOKEN
            player_label = "Player 2 (O)"
        
        valid_input = False
        col = -1

       # Input is mandatory and wont let player proceed
        while not valid_input:
      
            try:
               # Players can either press number from 1 - 7, press 's' to save or exit using 'q'
                user_input = input(f"{player_label}, choose column (1-7), 'S' for Save or 'Q' for Quit ")
               # Game gets saved 
                if user_input.lower() == 's':
                    save_game(game_board)
                    printing_board_game(game_board)
                    continue
               # PlayerS can quit the game
                if user_input.lower() == 'q':
                    print("Exiting game.")
                    return
                
                col = int(user_input) - 1
               
                # Column has to be within range for it to be valid
                if not (0 <= col < COLUMN_COUNT):
                    print("The number you choose is not possible. Please choose any number between 1-7.")
                elif not is_valid_column(game_board, col):
                    print("The column is full, you have to choose another column.")
                else:
                   # If all the checks are passed then move is valid
                    valid_input = True
                   
            except ValueError:
               # Used for inputs other than S or Q for error handling purposes
                print("You are only allowed to use whole numbers, 'S' or 'Q' ")

        # The column where the disc will land gets calculated
        row = check_lowest_row(game_board, col)

       # Board gets updated
        drop_disc_inside(game_board, row, col, current_token)
        printing_board_game(game_board)

       # Used to find if after a move player has won
        if winning_move(game_board, current_token):
            print(f"Good job, you have won {player_label} wins!!")
            has_game_ended = True
           
         # Draw is displayed if no winner
        elif draw_check(game_board):
            print("I am sorry! Its a draw")
            has_game_ended = True

       # The two players can change turns
        turn += 1
        turn = turn % 2

# Start of testing for main core logic

def run_tests():
    """ Firstly main check are performed on core functions, board creation and emptiness before 
    any move can take place is tested. Gravity is confirmed to ensure lowest row is being selected.
    Column is also validated.
    """
   
    print("Checks are being run", end=" ")
    
    # Testing board is created
    board_test = createboard()
    assert board_test.shape == (NUMBER_OF_ROWS, COLUMN_COUNT), "Error, The board size is not properly matched."
    assert board_test.sum() == 0, "Error, the new board is not empty."

    # Ensures the logic for test colum is valid and sound
    assert is_valid_column(board_test, 3) == True, "Error: Empty column should be valid."
    board_test[0][3] = 1 
    assert is_valid_column(board_test, 3) == False, "Error: Full column should be invalid."

    # Gravity is tested
    sim_board = createboard()
    TEST_COL = 3
    
    # Checks to see if disc will land in bottom row
    assert check_lowest_row(sim_board, TEST_COL) == (NUMBER_OF_ROWS - 1), "Error: Problem occured Gravity has failed on an empty column."
    
   # Finds if after filling lowest cell if disc will land above or not
    sim_board[NUMBER_OF_ROWS - 1][TEST_COL] = PLAYER1S_TOKEN
    
    assert check_lowest_row(sim_board, TEST_COL) == (NUMBER_OF_ROWS - 2), "Error: Problem occured Gravity could not stack"

    print("Successfull")

# Execution of game starts

if __name__ == "__main__":
    
    run_tests()
    
    print("Test have been succesfull, game will start shortly")
    start_playing_game()
