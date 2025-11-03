import numpy

ROW = 6
COL = 7
def createboard():
    board = numpy.zeros((ROW,COL))
    return board

board = createboard()
print(board)

