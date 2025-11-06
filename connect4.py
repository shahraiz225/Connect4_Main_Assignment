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


testing_grid = createboard()

assert is_valid_column(testing_grid, 3) == True, "Checking to see Validation error, if empty column is incorrectly marked as invalid"

testing_grid[0][3] = 1

assert is_valid_column(testing_grid, 3) == False, "Checking to see Validation error: if full column is incorrectly marked as valid"

print("is_valid_column function has passed all checks satisfactory")
