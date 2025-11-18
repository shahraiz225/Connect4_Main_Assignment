# Connect 4 - Masters Assignment for Python module  ITNPACI



## Overview

This project will be about Connect 4 game that will be built using python language. The project will be a complete, fully fledged runnable game which will be made for Master’s assignment, module ITNPACI. The objectives are to provide adequate testing and for the final result to show a clean and efficient game that utilises python data structures as well as Numpy libraries for more efficiency using its wide variety of libraries.

Two players use coloured discs in a grid with the end goal being of connecting 4 discs either horizontally, vertically or diagonally.

### Requirements

Implementation Requirements: Implementation of your Connect Four game in Python must meet the following basic requirements:

•	Develop a fully-fledged working text based python game that utilizes user interface and turn management.

•	Demonstrate process of game development by utilizing private git repository and making regular updates.

•	Including a READ.me file which describes the code without going in too much depth but also explain the code base and how to execute it.

•	Game rules need to be validated using assert statements as well as try except statements for input  safety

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

To help create connect 4 game I used 2 d numpy arrays with fixed dimensions of ROW = 6 and COL = 7. An integer gets stored for each entry in the array.
0 represents and empty cell
1 will be used by the player 1s disc
2 wil be used by the player 2s disc

The reason for implementing numpy in my connect 4 project instead of utilising list-of-list for python allows for more efficient row/column operations for example actions such as flipping the board as well as helping logic remain readable and compact.

### create_board()

This block of code initialises state of connect 4 game. The create_board() function creates an empty 6 by 7 grid which is filled by zeroes using numpy.zeroes .  





