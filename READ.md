# Connect 4 - Masters Assignment for Python module  ITNPACI



## Overview

This project will implement a Connect 4 game that will be built using python language. The projects goal is to build complete, fully fledged functional game ***. The objectives are to provide adequate testing and for the final result to show a clean and efficient game that utilises python data structures as well as Numpy libraries for more efficiency using its wide variety of libraries.

Two players use  discs in a grid with the end goal being of connecting 4 discs either horizontally, vertically or diagonally.



### Requirements

Implementation Requirements: Implementation of  Connect Four game in Python must meet the following basic requirements:

•	Develop a fully-fledged working text based python game that utilizes user interface and turn management.

•	Demonstrate process of game development by utilizing private git repository and making regular updates.

•	Including a READ.me file which describes the code without going in too much depth but also explain the code base and how to execute it.

•	Game rules need to be validated using assert statements as well as try, except statements for input  safety

•	functionality has to be implemented that wull allow game data to be stored as well as exported

•	Documentation description: Algorithms and code that will be used in developing the game needs to have detailed inline comments and as well as using jupter notebook.


## Setup and Execution

### 1.	Requirements

Before the game can start, the environment use has to meet certain criterias:

•	Python version 3 or above has to be installed 

•	Numpy library to work with array manipulation

### 2.	Dependencies and Tools

NumPy Library	Game logic, flipping the board as well as board creation

VIM	Used to write the program, edit, test as well as further exploration. It is not required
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

Connect 4 game uses a 2 dimensional numpy arrays with fixed dimensions of ROW = 6 and COL = 7. An integer gets stored for each entry in the array.
0 represents and empty cell
1 will be used by the player 1s disc
2 wil be used by the player 2s disc

The reason for implementing numpy in my connect 4 project instead of utilising list-of-list for python allows for more efficient row/column operations for example actions such as flipping the board as well as helping logic remain readable and compact.

### create_board()

This block of code initialises state of connect 4 game. The create_board() function creates an empty 6 by 7 grid which is filled by zeroes using numpy.zeroes . The board object which is an object created from function, the variable 'board' has been chosen which holds the object. This board object is then used by other functions for reading and updating the game state.

**Rationale behind the aproach**

. The reason for choosing numpy.zeros was to give a predictible starting state. The shape (ROW,COL) shows that the dimensions are fixed by constants, whenever the board size changes the values of ROW and COL must change. Having a specific function assigned for creation makes the logic testable and modulance for instance a newly created board could be asserted that it only holds zeroes.

### is_valid_column(board,column)

**Purpose**

The is_valid_column function checks if a chosen column is avaible for making a move. If a column in Connect 4 is full it means that the top cell is occupied.

Input/Output:

Input:

board: reference to Numpy board which represents state of game

column: player choses an integer index(0-6).

Output:

True If column is not full it means that there is space to place a disck in it.
False if the column is already filled at the top.

Significance:
It will act as a safety feature before a move is made to place a disc in the game. It exists as a way to block illegal moves, prvents crashes caused by accessing array row that doesnt actually exist for example dropping into an occupied column. This function will be used in the main game loop in an **if** statement.

Example

if is_valid_column(board, column_index):
**Compute the lowest row and place a token**
else:
**ask player fo another column**
The code above helps make code easier to test and reason. Separating "checking validity" and "placing disc" into two different problems.

### check_lowest_row(game_board, column_targeted)

**Purpose**

The function is used to model gravity behaviour in connect 4 game. When the player selects a column, the disc needs to be placed in the lowest empty row in the column.

Functionality:

It repeatedly executes a set of statements from the bottom row(ROW - 1) to the top row(0). One of the action it does is checking each row, whether the cellin that row as well as the chosen column is 0(empty). The "column full" is true if no empty cell is found and it returns-1.

**Significance** 

The function comes immediately after is_valid_colum. is_valid_column helps solves question "Can i play here?" , check_lowest_row on the other hand helps answer "Where the disc lands?". The reason for splittimg thesetwo is because of clarity and improvement with correctness tests. 

### drop_disc_inside(game_board, row, column, piece_id)

**Purpose**

This function is primarily used for mutating the board and the disc gets placed in the appropriate position. When a player makes a move in the game and selects a column the program checks if the column is valid. Once the validity is confirmed the the disc gets placed in the lowest possible row, finaly the function is applied to numpy.

**Functionality:**

There are four paramter inside the drop_disc_inside function, game_board, row, column and piece_id.
game_board is a NumPy 2 D array which is representing the grid,row is the index where the disc will is going to land, column is the column index that is the target and finally the piece_id is an integer token where player 1 uses 1 and player 2 chooses 2.

**Execution**

A single line 'game_board[row][column] = piece id

For this block of code there is an underlying assumption that row and column are validated by earlier functions is_valid_column and check_lowest_row.

**Style, Efficiency, Reliability**

The functions name clearly describes its action with explicit parameters, the time required to run this function is O(1). The probabilitly of inconsistency by accidents is reduced by keeping direcy=t board writes in a single location.

Design choice and Alternatives

A direct and simple wway would be to write this task inside the main game loop. Nonethless breaking down this write into its separate function helps improve clarity and functionality. Another benefit is it keeps main loop cleaner and easier to read, aiding unit testing of changes to the game state. It would also help with future extension for example an undo functionality.

### printing_board_game(game_board)

The following function makes up the main game interface for the text based game environment. The purpose of this function is to translate the numeric representation of the game board into a visual representation that allows usesers to make desicions.

Functionality

Prints heador row to guide user input with columns labeled 1-7

prints horizontal separators for visual structure. It performs iterations over each row of Numpy array, the 0 will get printed as bkank space with x beingused by player 1 and O being used by player 2.

Style,Efficiency andReliability

The game has been created with putting importance on readability, the symbols used to represent players(either X or O) are standard as well.The function performs loops over 42 cells.There is priority given to simpler solutuons first insteadof relying on micro_optimizations. The printing logic is read_only, it is safe to invoke repeatedly since the state doesnt change.

Design Choice and Alternatives

Alternative options:

Numpy array can be printed directly, coding could be faster but unreadale, complex art and animations could b eused but would result in less clarity.The design of choice focuses on clarity and robustness. The design also supports textual representation nature of the assignment.

### winning_move(game_board, piece_id)

This function helps classify whether players who has been assigned the piece denoted by piece_id has acheieved 4 in a room which is the winning criteria for the connect 4 game. Whenever a move is made this function.

**Functionality**

Function searches the board systematically in multiple ways, firstly;

Vertical Checks, horizontal checks, positive diagonal checks and negative diagonal checks.

Style,Efficiency and Reliability

Code for this section is divided into four very easy to read sections, it is accompaniedby comments explaining in detail. The rational behind choosng specific loops was to avoid unneccessary checks and out of bounds access. All different combinations for connect 4 are accounted for documented as well as providing checking patterns and clearn indexing.

Design choice and Alternatives

A different approach that could have been taken was numpy based_vectorization. The board could also have been transformed into strings, one of the readon the current loop based approach was chosen was due to its reasoning and ability to explain to a approriate degree. Another reason is that unit testing is a lot simpler and easier to apprach than in alternative methods.

## draw_check(game_board)

Purpose

This function will check if the game has resulted in a draw. A draw will occur when the board is full and no moves can be made without a winner being declared.

Functionality

Iterations are being run over various generators. Each column is checked and if a particular column has space at the columns top the function will return false on the contrary if there are no valid columns then the method returns true since no moves are available.

Style, Efficiency and Reliability

 One of the benefits is that existing logic can beused rather than resorting to copying anothe logic which might be redundant. There does not need to be any requirement to check entire row and the function just checks the top row. This makes the task of verification rather lightweight. Using is_valid_column makes sure the draw detecion uses same concept.

 Design Choice and Alternatives

 An altertive that could have been chosen was checking to see if there were any zeroes using numpy function which would improve efficiency. By using is_valid_column there remains no confusion regarding implementatio of empty cells and makes it easier to follow game rules.

 ## Save and load imeplementation

 ## load_game()

 Purpose 

 Previously saved game gets loaded and the board constructs it so that the players can start playing from where they left off.The funtion tried to read te connect 4 save file which has been stored in txt format using numpy.loadtxt. Numpy array represents the saved board, if an error occurs then the following message gets printed save file not found.

 Style, Efficiency and Reliability

 Clear messages will be printed describing what went wrong and what to do next, the player will have adequate information even if they dont have ectensive knowledge of computers. The game just has a 6x7 grid which is extremely easy to make. For errors and making sure they dont break the game try/except gets used.

 Design Choice and Alternatives

 There could have been a requirement for a file to exist and the gaame not work without one, the save format could have been a lot more complex with metadata.

 One of the reason this current method was chosen was its simplicity and adherence to robustness while also satisfying the requirements of the assignment while also being user friendly.

 ## Quit command

 

































