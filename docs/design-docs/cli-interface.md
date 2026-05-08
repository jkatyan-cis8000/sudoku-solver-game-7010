# CLI Interface Design Document

## Overview
The `sudoku/cli.py` module provides a command-line interface for playing Sudoku.

## Architecture

### Core Functions

#### `display_grid(grid)`
Renders the 9x9 grid with:
- Column headers (0-8)
- Row headers (0-8)
- Visual separators for 3x3 subgrids
- Empty cells shown as `.`

#### `get_user_input()`
Prompts user for input in format `row,col,value`.
- Returns tuple `(row, col, value)` or `None` on quit/error
- Validates format and value ranges
- Handles invalid input gracefully

#### `check_mistake(grid, row, col, value)`
Validates a move against Sudoku rules:
- Checks if cell is already filled
- Validates against row, column, and 3x3 box
- Returns `(is_mistake, reason)` tuple

#### `get_hint(grid, solution)`
Provides a hint by revealing a correct value at an empty cell.

#### `play_sudoku()`
Main game loop that:
1. Generates a puzzle
2. Displays the grid
3. Processes user input
4. Checks for mistakes
5. Detects completion
6. Shows solution on quit

## Usage

```bash
python3 -m sudoku.cli
```

## Integration

The CLI module depends on:
- `sudoku.core`: Grid validation functions
- `sudoku.generator`: Puzzle generation

## Future Enhancements

- Undo/redo functionality
- Difficulty selection menu
- Timer tracking
- High score system
- Multiple game modes
- Input validation before processing
