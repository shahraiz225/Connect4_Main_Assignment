# Connect 4 - Masters Assignment for Python module  ITNPACI

## Text Based Connect 4 Game

## Overview

This project will implement a Connect 4 game that will be built using Python language. The goal of this project is to build a functional python Connect 4 game. The objectives are to provide adequate testing and for the final result to show a clean and efficient game that utilises Python data structures as well as NumOy libraries for more efficiency using its wide variety of libraries.

The objective in a connect 4 game is for 2 players to play against each other on a board where the criteria for winning in placing 4 consecutive discs in a row either horizontal, vertical or diagonal.

### Requirements

Implementation Requirements: Implementation of Connect Four game in Python must meet the following basic requirements:

•	Develop a fully-fledged working text based python game that utilizes user interface and turn management.

•	Demonstrate process of game development by utilizing private git repository and making regular updates.

•	Including a READ.me file which describes the code without going in too much depth but also explain the code base and how to execute it.

•	Game rules need to be validated using assert statements as well as try, except statements for input  safety

•	functionality has to be implemented that wull allow game data to be stored as well as exported

•	Documentation description: Algorithms and code that will be used in developing the game needs to have detailed inline comments and as well as using jupter notebook.


## Setup and Execution

### 1.	Requirements

Before the game can start, the environment use has to meet certain criteria:

•	Python version 3 or above has to be installed 

•	Numpy library to work with array manipulation

### 2.	Dependencies and Tools

NumPy Library	game logic, flipping the board as well as board creation

VIM	Used to write the program, edit and test as well as for further exploration. It is not required.
VS Code IDE that can be used for late stage development and debugging


## Installation steps

### Bash

**Clone**

git clone htts://github.com/shahraiz225/Connect4_Main_Assignment.git


**Moving into folder**

cd Connect4_Main_Assignment

### Dependency Installation

**Vim installation (optional)**

Sudo apt install vim 

**Execute game**

Python connect4.py

## Game Structure Breakdown: Core Design and Logic Functions Explanation

Connect 4 game uses a 2-dimensional NumPy arrays with fixed dimensions of ROW = 6 and COL = 7. An integer gets stored for each entry in the array.
0 represents an empty cell
1 will be used by the player 1's disc
2 wil be used by the player 2's disc

The reason for implementing numpy in the connect 4 project instead of utilising listt for python allows for more efficient row/column operations for example actions such as flipping the board as well as helping logic remain readable and compact.

## Functions



### create_board()

This block of code initialises the state of connect 4 game. The create_board() function creates an empty 6 by 7 grid which is filled by zeroes using numpy.zeroes. The board object, which is an object created from function, the variable 'board' has been chosen which holds the object. This board object is then used by other functions for reading and updating the game state.

**Rationale behind the approach**

. The reason for choosing numpy.zeros was to give a predictible starting state. The shape (ROW,COL) shows that the dimensions are fixed by constants, whenever the board size changes the values of ROW and COL must change. Having a specific function assigned for creation makes the logic testable and modulance for instance a newly created board could be asserted that it only holds zeroes.

### is_valid_column(board,column)

**Purpose**

The is_valid_column function checks if a chosen column is available for making a move. If a column in Connect 4 is full, it means that the top cell is occupied.

Input/Output:

Input:

board: reference to Numpy board which represents state of game

column: the player chooses an integer index(0-6).

Output:

True If column is not full it means that there is space to place a disc in it.
False if the column is already filled at the top.

Significance:
It will act as a safety feature before a move is made to place a disc in the game. It exists as a way to block illegal moves, prevents crashes caused by accessing array row that doesnt actually exist for example dropping into an occupied column. This function will be used in the main game loop in an **if** statement.

**Example**

if is_valid_column(board, column_index):
**Compute the lowest row and place a token**
else:
**ask player for another column**
The code above helps make code easier to test and reason. Separating "checking validity" and "placing disc" into two different problems.

### check_lowest_row(game_board, column_targeted)

**Purpose**

The function is used to model gravity behaviour in connect 4 game. When the player selects a column, the disc needs to be placed in the lowest empty row in the column.

Functionality:

It repeatedly executes a set of statements from the bottom row (ROW - 1) to the top row (0). One of the actions it does is checking each row, whether the cellin that row as well as the chosen column is 0(empty). The "column full" is true if no empty cell is found and it returns-1.

**Significance** 

The function comes immediately after is_valid_colum. is_valid_column helps solves question "Can I play here?" , check_lowest_row on the other hand helps answer "Where does the disc lands?". The reason for splitting these two is because of clarity and improvement with correctness tests. 

### drop_disc_inside(game_board, row, column, piece_id)

**Purpose**

This function is primarily used for mutating the board, and the disc gets placed in the appropriate position. When a player makes a move in the game and selects a column, the program checks if the column is valid. Once the validity is confirmed the the disc gets placed in the lowest possible row, finally the function is applied to NumPy.

**Functionality:**

There are four paramters inside the drop_disc_inside function: game_board, row, column and piece_id.
game_board is a NumPy 2D array which is representing the grid, row is the index where the disc is going to land, column is the column index that is the target, and finally the piece_id is an integer token where player 1 uses 1 and player 2 chooses 2.

**Execution**

A single line 'game_board[row][column] = piece id

For this block of code there is an underlying assumption that row and column are validated by earlier functions is_valid_column and check_lowest_row.

**Style, Efficiency, Reliability**

The function's name clearly describes its action with explicit parameters, the time required to run this function is O(1). The probability of inconsistency by accidents is reduced by keeping direcy=t board writes in a single location.

**Design Choice and Alternatives**

A direct and simple way would be to write this task inside the main game loop. Nonethless, breaking down this write into its separate function helps improve clarity and functionality. Another benefit is it keeps the main loop cleaner and easier to read, aiding unit testing of changes to the game state. It would also help with future extensions for example an undo functionality.

### printing_board_game(game_board)

The following function makes up the main game interface for the text-based game environment. The purpose of this function is to translate the numeric representation of the game board into a visual representation that allows users to make decisions.

**Functionality**

Prints header row to guide user input with columns labelled 1-7.

prints horizontal separators for visual structure. It performs iterations over each row of NumPy array, the 0 will get printed as blank space with x being used by player 1 and O being used by player 2.

**Style, Efficiency and Reliability**

The game has been created with importance put on readability, the symbols used to represent players (either X or O) are standard as well. The function performs loops over 42 cells. There is priority given to simpler solutions first instead of relying on micro-optimizations. The printing logic is read_only, it is safe to invoke repeatedly since the state does not change.

**Design Choice and Alternatives**

Alternative options:

NumPy arrays can be printed directly, coding could be faster but unreadale, complex art and animations could be used but would result in less clarity.The design of choice focuses on clarity and robustness. The design also supports the textual representation nature of the assignment.

### winning_move(game_board, piece_id)

This function helps classify whether players who have been assigned the piece denoted by piece_id have acheieved four in a room, which is the winning criteria for the Connect 4 game.

**Functionality**

The function searches the board systematically in multiple ways, firstly;

Vertical checks, horizontal checks, positive diagonal checks and negative diagonal checks.

**Style, Efficiency and Reliability**

Code for this section is divided into four very easy-to-read sections, it is accompanied by comments explaining in detail. The rational behind choosing specific loops was to avoid unneccessary checks and out of bounds access. All different combinations for Connect 4 are accounted for documented as well as providing checking patterns and clearn indexing.

**Design Choice and Alternatives**

A different approach that could have been taken was numpy based_vectorization. The board could also have been transformed into strings, one of the reason the current loop based approach was chosen was due to its reasoning and ability to explain to an approriate degree. Another reason is that unit testing is a lot simpler and easier to approach than in alternative methods.

### draw_check(game_board)

**Purpose**

This function will check if the game has resulted in a draw. A draw will occur when the board is full and no moves can be made without a winner being declared.

**Functionality**

Iterations are being run over various generators. Each column is checked, and if a particular column has space at the columns top the function will return false on the contrary, if there are no valid columns then the method returns true since no moves are available.

**Style, Efficiency and Reliability**

 One of the benefits is that existing logic can be used rather than resorting to copying other logic which might be redundant. There does not need to be any requirement to check entire row and the function just checks the top row. This makes the task of verification rather lightweight. Using is_valid_column makes sure the draw detection uses the same concept.

**Design Choice and Alternatives**

 An alternative that could have been chosen was checking to see if there were any zeroes using NumPy function which would improve efficiency. By using is_valid_column there remains no confusion regarding implementatioN of empty cells and IT makes it easier to follow game rules.

 ### Save(export) and load(import) imeplementation

 **Purpose and functionality**

Export functionality is implemented by save_game, save_game function firstly saves the Connect 4 game to a txt file and then sends it to your local computer's specified location that has been chosen.The load function constructs the saved game already existing in your computer and data gets printed into a numpy array for players to start off where they saved their game.

Save and load functions are implemented into the connect 4 text file as per requirements, both these features exist as separate functions but are implemented into the main game loop By pressing 'S' in the terminal the board gets reprinted and the players get to play at the same time without suffering any disruptions.

**Design Rationale**

The rationale behind choosing is that one of the problems that can occur is when file manipulations get mixed up with input handling so as a response to that this particular function was chosen. Another benefit is that save and load functions can be extended easier.

**Alternatives**

Instead of placing save and load inside of a function, classes could have been implemented.

### Quit_game

Quit game does not need to exist as a separate function and is utilised and coded under start_playing_game function because it just needs a simple 'Q' command that is written.

**Purpose**

The reason for this function is that once players end playing the connect 4 game they might want to quit but not possess the expertise to do so being able to type 'Q' makes the process linear and simpler for the average person.

**Design Rational**

When deciding the best approach, one of the ways was to simplify and not create an extra function to make the code more optimised since for this function only the keyword 'return' is needed to make the code more predictable and easier to understand.

**Alternatives**

A dedicated function could have been used for Quit functionality which would make code less optimised while adding more structure. 

 
  ### load_game()

**Purpose** 

 Previously saved game gets loaded and the board constructs them so that the players can start playing from where they left off. The function tried to read the Connect 4 save file, which has been stored in txt format, using numpy.loadtxt. Numpy array represents the saved board, if an error occurs then the following message gets printed save file not found.

 **Style, Efficiency and Reliability**

 Clear messages will be printed describing what went wrong and what to do next, the player will have adequate information even if they dont have extensive knowledge of computers. The game just has a 6x7 grid, which is extremely easy to make. For errors and making sure they dont break the game, try/except gets used.

 **Design Choice and Alternatives**

 There could have been a requirement for a file to exist and the game not work without one, the save format could have been a lot more complex with metadata.

 One of the reasons this current method was chosen was its simplicity and adherence to robustness while also satisfying the requirements of the assignment while also being user friendly.

 ### start_playing_game
 
 **purpose**

This one of the most import functions for the Connect 4 game serving as the 'backbone' or the brain for the game. This function helps co-ordinate various parts such as the functionality of save(export)/load(import), input handling, win checking and
updating the state of the game.

 **Functionality**

 1. <ins>Start</ins>

Before players are about to start a new game this function allows users to ask if they want to play a previously saved game. Players will then have 2 options, either they can load a previously saved game or they can start a fresh game. The board gets printed following the decision that the user makes.

2. <ins>Player order</ins>

Turn is used to help switch between player 1 and player 2 making sure that both players are able to make their move.

3. <ins>Input handling</ins>

start_playing_game function has loops that iterate and for every iteration prompts are given, one prompt says that you can choose between one and seven for column, there is one prompt for save and quit as well. 

Except handling using try/except helps prevent invalid numerical values being used by players. If a number chosen is valid it is checked whether it falls into the range and if so then disc falls in that particular column.

4. <ins>Executing Move </ins>

When player makes a choice and inputs a number start_playing function check_lowest_row is used to find correct row, drop_disc_inside and print_board_game are called to firstly update the board and then visualise the updated board.

5. <ins>Win and Draw Detection</ins>
For win detection winning_move function is called upon and if there is no winner then draw_game function is called and it is used to check if the board is full.

**Style, Efficiency and Reliablility**

The progress is extremely linear and straightforward for this function, load then  loop play, validation and update occur, finally outcome gets checked. This function doesnt need to do any major work or action, helper functions have already been defined and start_playing_game function just makes sure that everything runs smoothly.
Part of reliability is making sure that the game doesnt crash if input not accepted by game is entered.

 **Why this approach**

The reason I choose to implement the game in this manner of way is that everything can be contained inside a control function, core methodology at the same time can also be 

 **Design Choice and Alternatives**

One of the ways this function could have been changed is if input handling was put inside another function to make it separate. Another alternative is to use object-oriented programming and use a class instead of functions helping satisfy modular principles.

### run_tests

 **Purpose**

This function acts as a testing block before the game even starts, the reason for this approach was to promote reliability proactively.

 **Functionality**

 **Tests and Asserts**

A status message will get printed before the game starts, it will check whether cells are empty and whether the shape is correct. The second test is for is_valid_column to confirm and initialise validity of empty column. 

Another test is for check_lowest_row to confirm if the lowest row is the bottom row in empty column. After a disc is placed after a move is made the nect lowest row has to be one above it. There will be an AssertionError if assertion fails making sure game does not run with broken logic.

 **Style, efficiency and Reliability**

To prevent bugs during gameplay critical logic issues are caught in the beginning.. The assert and tests run once at the beginning only for efficiency and the tests are targeted for imoortant functions only.

**Why this approach**

In line tests using assert help will simplicity as well, correctness measures checking varius aspects of the game is done to a professional standard.It also helps provide a balance between clean and a lightweight approach. Using this method of testing also ensures you are not limited by computing power because upu dont need external libraries, improving efficiency.


**Design Choice and Alternatives**

For test function a framework could have been for example pytest, anoyher change that could have been implemented is that putting emphasis on manual testing only 

## Optimisation tecniques used


 ### Numpy array
 

**Benefits and Effectiveness**

The game board could have been designed using python lists instead of numpy array but numpy array provide more benefits such as providing faster updates, being compatible with numpy.savetxt and numpy.load.txt allowing for efficient serialisation. Python lists had one drawback which was higher overhead.Numpy arrays are significantly  faster than nested python_lists


### Winning_move search space


**Benefits and Effectiveness**

One way that current code base has been optimised is by instead of just checking every cell in all directions the algorithm will only check where 4 in a row is possible. There is no need for unneccessary comparisons as well as out-of-bound conditions that are not needed. The number of checks needed get reduced quite drasticaally.


### Benefecial Gravity Simulation


**Effectiveness**

Instead of wasting time and computing power using check-lowest_row the game only inspects one column starting from bottom and then when the function finds an empty cell it stops.This process using Numpy Array helps increase efficiency and optimises the code significantly.  


### Draw detection


**Benefits**

The function for draw detection is a lot more efficient since it doesnt have to scan all 42 cells and only checks the top cells each column thereby making the process significantly faster, the validation logic also gets reused for consistency.


### Small optimisations

The game has been broken into smaller functions that help with decreasing the amount of computations that are repeated, it also helps with improving maintainability. There is also an emphasis on not duplicating logic as well.


## Graphical User Interface based Connect 4 game

### How to run GUI based connnect 4 game

**Installation steps**

**Install pygame**

pip install pygame

**How to execute the game**

python gui.py


## Screenshot and Output demonstration




### Test









![Tests Screenshot](Test.png)











### Empty board












![Tests Screenshot](text_empty_board.png)














### Gameplay










![Tests Screenshot](text_gameplay.png)











### Input Error numerical









![Tests Screenshot](invalid_input.png)











### Input error Outside range










![Tests Screenshot](invalidinput2.png)









### Full Column error








![Tests Screenshot](full_column_error.png)








### Save game







![Tests Screenshot](save_game.png)








### Load game







![Tests Screenshot](load_game.png)








### Quit game








![Tests Screenshot](quit_game.png)







### Win condition



#### Vertical win






![Tests Screenshot](win_vertical.png)







#### Horizontal win 







![Tests Screenshot](win_horizontal.png)







#### Postive Diagonal Win







![Tests Screenshot](win_diagonal_positive.png)







#### Negative diagonal win







![Tests Screenshot](win_diagonal_negative.png)







### GUI Game Output



#### Empty board







![Tests Screenshot](gui_empty_board.png)








#### Hover preview







![Tests Screenshot](gui_hover_disc.png)









#### GUI Mid Game







![Tests Screenshot](gui_gameplay.png)








#### Gui Win Screen







![Tests Screenshot](gui_win.png)








## Bibliography

**Python documentation**
https://docs.python.org/3/

**NumPy Documentation**
https://numpy.org/

**Pygame Documentation**
https://www.pygame.org/docs/

**Git documentation**
https://git-scm.com/docs

























 

 

 







































