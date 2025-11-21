import numpy as np


NUMBER_OF_ROWS = 6
COLUMN_COUNT = 7
PLAYER1S_TOKEN = 1
PLAYER2S_TOKEN = 2

def createboard():
   board = np.zeros((NUMBER_OF_ROWS, COLUMN_COUNT))
   return board

def is_valid_column(board,column):

    if board[0][column] == 0:
        return True

    else:
        return False
                    

def check_lowest_row(game_board, column_targeted):
    
    for row_index in range(NUMBER_OF_ROWS - 1, -1, -1):
        
        if game_board[row_index][column_targeted] == 0:
            return row_index

    return -1


def printing_board_game(game_board):
    """
    """

    print(" " + " ".join(str(i + 1) for i in range(COLUMN_COUNT)))

    board_flipped = np.flipud(game_board) 
    
    for boards_spaces in board_flipped:
        building_display = "|"
        for disc_value in boards_spaces:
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
    return False

def winning_move(game_board, id_of_piece):
    return False


def start_playing_game():
    """ Main game logic """
    game_board = createboard()
    has_game_ended = False
    player_order_index = 0

    while not has_game_ended:
        # 1. Determine Player Label
        if player_order_index == 0:
            id_of_piece = PLAYER1S_TOKEN
            players_label = "Player 1 (X)"
        else:
            id_of_piece = PLAYER2S_TOKEN
            players_label = "Player 2 (O)"

        # 2. Print Board
        printing_board_game(game_board)

        # 3. Input Validation
        allowed_move = False
        column_index = 0
        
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

        # 4. Drop Piece
        # FIXED: Used correct variable 'column_index' and function 'drop_disc_inside'
        final_row_position = check_lowest_row(game_board, column_index)
        drop_disc_inside(game_board, final_row_position, column_index, id_of_piece)

        # 5. Check Game Over (FIXED: Indented INSIDE the loop)
        if draw_check(game_board):
            printing_board_game(game_board)
            print("No more moves left, its a draw!")
            has_game_ended = True
        
        # 6. Switch Turn (FIXED: Indented INSIDE the loop)
        player_order_index = (player_order_index + 1) % 2

# --- EXECUTION ---

if __name__ == "__main__":
    print("\n--- Phase 1 Verified: Game Loop Running ---")
    start_playing_game()






def run_tests():
    print("Running correctness checks...", end=" ")
    
    # Test 1: Board Creation
    board_test = createboard()
    assert board_test.shape == (NUMBER_OF_ROWS, COLUMN_COUNT), "Error: Board size mismatch."
    assert board_test.sum() == 0, "Error: New board is not empty."

    # Test 2: Column Validation
    assert is_valid_column(board_test, 3) == True, "Error: Empty column should be valid."
    board_test[0][3] = 1 # Fill the top spot
    assert is_valid_column(board_test, 3) == False, "Error: Full column should be invalid."

    # Test 3: Gravity Logic
    sim_board = createboard()
    TEST_COL = 3
    
    # Should return bottom row (5)
    assert check_lowest_row(sim_board, TEST_COL) == (NUMBER_OF_ROWS - 1), "Error: Gravity failed on empty col."
    
    # Fill bottom slot
    sim_board[NUMBER_OF_ROWS - 1][TEST_COL] = PLAYER1S_TOKEN
    # Should return row 4
    assert check_lowest_row(sim_board, TEST_COL) == (NUMBER_OF_ROWS - 2), "Error: Gravity failed to stack."

    print("PASSED ✅")

# --- EXECUTION ---

if __name__ == "__main__":
    # Run the tests first
    run_tests()
    
    print("\n--- Phase 2: Tests Passed. Starting Game ---")
    start_playing_game()
