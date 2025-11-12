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
    
    ""
    for row_index in range(NUMBER_OF_ROWS - 1, -1, -1):
        
        if game_board[row_index][column_targeted] == 0:
            return row_index

    return -1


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


