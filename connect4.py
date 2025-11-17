import numpy

ROW = 6
COL = 7
def createboard():
    board = numpy.zeros((ROW,COL))
    return board

board = createboard()
print(board)


def is_valid_column(board,column):

    if board[0][column] == 0:
        return True

    else:
        return False
                    

def check_lowest_row(game_board, column_targeted):
    
    for row_index in range(ROW - 1, -1, -1):
        
        if game_board[row_index][column_targeted] == 0:
            return row_index

    return -1


def printing_board_game(game_board):
    """
    """

    print(" " + " ".join(str(i + 1) for i in range(COLUMN_COUNT)))

    board_flipped = numpy.flipud(game_board)

    for boards_spaces in board_flipped:
        building_display = "|"

        for disc_value in board_spaces:


            if disc_value == PLAYER1S_TOKEN:
                building_display += "X"    
            
            elif disc_value == PLAYER2S_TOKEN:
                building_display += "O"
            
            else:
                
                building_display += " "


            building_display += "|"

        print(building_display)

    print("-" * (COLUMN_COUNT * 2 + 1))


def drop_disc_inside(game_grid,row_index, index_of_column, id_of_piece):
    """
    """

    game_grid[row_index][index_of_column] = id_of_piece


def draw_check(game_grid):
    """
    """

    return not any(is_valid_column(board,c) for c in range(COLUMN_COUNT)

def winning_move(game_board, id_of_piece):
    ""
    ""
    
    for c_start in range(COLUMN_COUNT - 3):
        for r_idx in range(NUMBER_OF_ROWS):
            if (game_board[r_idx][c_start] == id_of_piece and game_board[r_idx][c_start+1] == id_of_piece and 
                game_board[r_idx][c_start+2] == id-of_piece and game_board[r_idx][c_start+3] == id_of_piece:
                return True
    
    for c_start in range(COLUMN_COUNT - 3):
        for r-idx in range(3, NUMBER_OF_ROWS):
            if (game_board[r_idx][c_start] == id_of_piece and game_board[r_idx-1][c_start+1] == id_of_piece and
                game_board[r_idx-2][c_start+2] == id_of_piece and game_board[r_idx-3][c_start+3] = id_of-piece):
                return True
    
    return False


def setup_game_sequence(game_board, starting_row, index_of_column, starting_row, index_of_column, rows_index_change ,columns_index_change, id_of_piece):
    ""
    ""

    for i in range(4):

        game_board[starting_row + i * column_index_change] = id_of_of_piece
        return game_board





            


def start_playing_game():
                   """ """
    game_board = create_board()


    has_game_ended = False
    player_order_index = 0

    while not has_game_ended:

        if player_order_index == 0:
            id_of_piece = PLAYER1_TOKEN
            players_label = "Player 1 (X)"

        else:
            id_of_piece = PLAYER2_TOKEN
            players_label = "Player 2 (0)"

        printing_board_game(game_board)

        allowed_move = False
        while not allowed_move:
    try:
        column_input = input(f"{players_label}, choose column (1-{COLUMN_COUNT}): ")
        column_index = int(column_input) - 1

        if not (0 <= column_index < COLUMN_COUNT):
            print(f"Range not valid, Choose number between 1 and {COLUMN_COUNT}.")
        elif not is_valid_column(game_board, column_index):
            print("Move not possible: Column is full, try again.")
        else:
            allowed_move = True

    except ValueError:
        print("Input not Valid; Enter whole number.")

                       
                       
                       
                       
        final_row_position = check_lowest_row(game_board, column_targeted)
        place_piece(game_board, final_row_position, column_targeted, id_of_piece)



    if draw_check(game_board):
        printing_board_game(game_board)
        print("No more moves left, its a draw!")
        has_game_ended = True


    player_order_index = (player_order_index + 1) % 2

















            
                
                
                 

              










board_creation_testing = create_board()

assert board_creation_testing.shape[0] == NUMBER_OF_ROWS, \
        "Board creation error : Height set is inncorrect. Does not meet expected number of rows."

assert board_creation_testing.shape[1] == COLUMN.COUNT, \
        "Board Creation erro : Board width is incorrect. Not matching number of columns."


assert board_creation_testing.sum() == 0, \
        "Board Creation error: Board is not empty, sum should be equal to zero"

print("create_board function passed all testing measures")




validation_of_grid = createboard()

assert is_valid_column(validation_of_grid, 3) == True, "Checking to see Validation error, if empty column is incorrectly marked as invalid"

validation_of_grid[0][3] = 1

assert is_valid_column(validation_of_grid, 3) == False, "Checking to see Validation error: if full column is incorrectly marked as valid"

print("is_valid_column function has passed all checks satisfactory")


TESTING_COLUMN = 3

simulated_board = create_board()

assert check_lowest_row(simulated_board, TESTING_COLUMN) == (NUMBER_OF_ROWS - 1), \
        "Error :Fresh column test failed: expected lowest row index."

simulated_board[NUMBER_OF_ROWS - 1][TESTING_COLUMN]=TOKEN_OF_PLAYER_1

assert check_lowest_row(simulated_board, TESTING_COLUMN) == (NUMBER_OF_ROWS - 2), \
        "ERROR : Failed to detect availaible slot for index 4 above token"

simulated_board[NUMBER_OF_ROWS - 2][TESTING_COLUMN] = TOKEN_OF_PLAYER_2
simulated_board[NUMBER_OF_ROWS - 3[TESTING_COLUMN] = TOKEN_OF_PLAYER_1
simulated_board[NUMBER_OF_ROWS - 4][TESTING_COLUMN] = TOKEN_OF_PLAYER_2

assert check_lowest_row(simulated_board, TESTING_COLUMN) ==1, \
        "ERROR : Loop failed to find the next opne row near top"

simulated_board[0][TESTING_COLUMN] = TOKEN_OF_PLAYER_1

assert check_lowest_row(simulated_board, TESTING_COLUMN) == -1, \
        "Error : Full column not correctly return error code (-1)"

print("Logic tests for gravity completed successfully")



if __name__ == "__main__":
    
    print("\n--- Verified the logic.Connect 4 game ---")
    play_game()
