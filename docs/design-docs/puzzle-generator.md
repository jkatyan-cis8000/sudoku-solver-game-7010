# Puzzle Generator Design Document

## Overview
The `sudoku/generator.py` module generates valid 9x9 Sudoku puzzles with varying difficulty levels.

## Architecture

### Core Functions

#### `generate_sudoku(difficulty='medium')`
- Generates a complete valid solution using algorithmic pattern generation
- Removes digits based on difficulty level
- Returns tuple of (puzzle_grid, solution_grid)

**Difficulty Levels:**
- `easy`: 30 cells removed
- `medium`: 40 cells removed  
- `hard`: 50 cells removed

#### `generate_unique_puzzle(difficulty='medium')`
- Ensures the generated puzzle has exactly one unique solution
- Uses backtracking solver to count solutions
- Retries generation if multiple solutions exist

### Helper Functions

#### `pattern(r, c)`
Generates the base pattern for a valid Sudoku solution using mathematical formula.

#### `shuffle(s)`
Randomly shuffles a sequence using `random.sample()`.

#### `find_empty(grid)`
Finds the first empty cell (value 0) in the grid.

#### `is_valid_move(grid, row, col, num)`
Validates if placing a number at a position follows Sudoku rules.

#### `count_solutions(grid)`
Counts total valid solutions using backtracking algorithm.

## Implementation Details

### Pattern Generation
Uses the formula: `pattern(r, c) = (base_size * (r % base_size) + r // base_size + c) % side`

Where `base_size = 3` and `side = 9`.

### Shuffling Strategy
1. Shuffle row groups (bands)
2. Shuffle rows within each band
3. Shuffle column groups (stacks)
4. Shuffle columns within each stack
5. Shuffle digit mapping

### Uniqueness Verification
The generator verifies uniqueness by:
1. Creating a puzzle with removed digits
2. Running a backtracking solver to count all solutions
3. Rejecting puzzles with >1 solution
4. Retrying until a unique solution is found

## Usage Example

```python
from sudoku.generator import generate_sudoku, generate_unique_puzzle

# Quick generation (may have multiple solutions)
puzzle, solution = generate_sudoku('medium')

# Guaranteed unique solution
puzzle, solution = generate_unique_puzzle('hard')
```

## Testing
Tests verify:
- Generated puzzles are valid 9x9 grids
- Solutions satisfy Sudoku constraints
- Difficulty levels produce expected number of empty cells
- Unique puzzles have exactly one solution

## Future Enhancements
- Support for custom difficulty (exact cell count)
- Symmetric puzzle generation
- Handcrafted puzzles with specific patterns
- Performance optimization for uniqueness checking
