import numpy as np


NUMBER_OF_ROWS = 6
COLUMN_COUNT = 7
PLAYER1S_TOKEN = 1
PLAYER2S_TOKEN = 2

def createboard():
   board = np.zeros((NUMBER_OF_ROWS, COLUMN_COUNT))
   return board

def is_valid_column(board, column):
    return board[0][column] == 0

def check_lowest_row(game_board, column_targeted):
    for row_index in range(NUMBER_OF_ROWS - 1, -1, -1):
        if game_board[row_index][column_targeted] == 0:
            return row_index
    return -1


def printing_board_game(game_board):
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
    game_board[row_index][index_of_column] = id_of_piece


def draw_check(game_board):
    return not any(is_valid_column(game_board, c) for c in range(COLUMN_COUNT))

def winning_move(game_board, id_of_piece):
     
     # Vertical checking
    for c in range(COLUMN_COUNT):
        for r in range(NUMBER_OF_ROWS - 3):
            if (game_board[r][c] == id_of_piece and game_board[r+1][c] == id_of_piece and 
                game_board[r+2][c] == id_of_piece and game_board[r+3][c] == id_of_piece):
                return True
    # 3.Positive diagonal slope checking
    for c in range(COLUMN_COUNT - 3):
        for r in range(NUMBER_OF_ROWS - 3):
            if (game_board[r][c] == id_of_piece and game_board[r+1][c+1] == id_of_piece and 
                game_board[r+2][c+2] == id_of_piece and game_board[r+3][c+3] == id_of_piece):
                return True
            
    # Horizontal checking
    for c in range(COLUMN_COUNT - 3):
        for r in range(NUMBER_OF_ROWS):
            if (game_board[r][c] == id_of_piece and game_board[r][c+1] == id_of_piece and 
                game_board[r][c+2] == id_of_piece and game_board[r][c+3] == id_of_piece):
                return True
    
            
    # 4. Negative diagonal slope checking
    for c in range(COLUMN_COUNT - 3):
        for r in range(3, NUMBER_OF_ROWS):
            if (game_board[r][c] == id_of_piece and game_board[r-1][c+1] == id_of_piece and 
                game_board[r-2][c+2] == id_of_piece and game_board[r-3][c+3] == id_of_piece):
                return True               

    
    return False


def start_playing_game():
    """ Logic behind the connect 4 game"""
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
                user_input = input(f"{player_label}, choose column (1-7): ")
                col = int(user_input) - 1

                if not (0 <= col < COLUMN_COUNT):
                    print("The number you choose is not possible. Please choose any number between 1-7.")
                elif not is_valid_column(game_board, col):
                    print("The column is full, you have to choose another column.")
                else:
                    valid_input = True

            except ValueError:
                print("You are only allowed to use whole numbers")

        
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

#Start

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
