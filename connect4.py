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
     
def check_lowest_row(game_board, column_targeted):
    for row_index in range(NUMBER_OF_ROWS - 1, -1, -1):
        if game_board[row_index][column_targeted] == 0:
            return row_index
    return -1


def printing_board_game(game_board):
    print("\n 1 2 3 4 5 6 7")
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
                 column_input = input(f"{players_label}, choose column (1-{COLUMN_COUNT}): ")
                 column_index = int(column_input) - 1

                 if not (0 <= column_index < COLUMN_COUNT):
                     print(f"Range not valid, Choose number between 1 and {COLUMN_COUNT}.")
                 elif not is_valid_column(game_board, column_index):
                     print("Move not possible: Column is full, try again.")
                 else:
                     valid_input = True

            except ValueError:
                print("You have to use whole numbers.")

        
        final_row_position = check_lowest_row(game_board, column_index)
        drop_disc_inside(game_board, final_row_position, column_index, id_of_piece)

       
        if draw_check(game_board):
            printing_board_game(game_board)
            print("No more moves left, its a draw!")
            has_game_ended = True
        
        
        player_order_index = (player_order_index + 1) % 2

#Start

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
