import random
from .core import is_valid_move


def generate_sudoku(difficulty='medium'):
    """
    Generate a valid Sudoku puzzle with varying difficulty levels.
    
    Args:
        difficulty: 'easy', 'medium', or 'hard' indicating how many digits to remove
        
    Returns:
        tuple: (puzzle_grid, solution_grid) where puzzle has empty cells and solution is complete
    """
    base_size = 3
    side = base_size * base_size
    
    def pattern(r, c):
        return (base_size * (r % base_size) + r // base_size + c) % side
    
    def shuffle(s):
        return random.sample(s, len(s))
    
    base_range = range(base_size)
    rows = [g * base_size + r for g in shuffle(base_range) for r in shuffle(base_range)]
    cols = [g * base_size + c for g in shuffle(base_range) for c in shuffle(base_range)]
    nums = shuffle(range(1, side + 1))
    
    board = [[nums[pattern(r, c)] for c in cols] for r in rows]
    
    solution = [row[:] for row in board]
    
    difficulty_levels = {
        'easy': 30,
        'medium': 40,
        'hard': 50
    }
    
    cells_to_remove = difficulty_levels.get(difficulty, 40)
    
    puzzle = [row[:] for row in board]
    cells = [(r, c) for r in range(side) for c in range(side)]
    random.shuffle(cells)
    
    for r, c in cells[:cells_to_remove]:
        puzzle[r][c] = 0
    
    return puzzle, solution


def count_solutions(grid):
    """
    Count the number of possible solutions for a given grid.
    
    Args:
        grid: 9x9 Sudoku grid
        
    Returns:
        int: Number of valid solutions
    """
    def backtrack(g):
        empty = find_empty(g)
        if not empty:
            return 1
        
        row, col = empty
        count = 0
        
        for num in range(1, 10):
            if is_valid_move(g, row, col, num):
                g[row][col] = num
                count += backtrack(g)
                g[row][col] = 0
                if count > 1:
                    break
        
        return count
    
    return backtrack([row[:] for row in grid])


def find_empty(grid):
    """
    Find the first empty cell (0) in the grid.
    
    Args:
        grid: 9x9 Sudoku grid
        
    Returns:
        tuple: (row, col) of empty cell or None if full
    """
    for r in range(9):
        for c in range(9):
            if grid[r][c] == 0:
                return (r, c)
    return None


def is_valid_move(grid, row, col, num):
    """
    Check if placing a number at the given position is valid.
    
    Args:
        grid: 9x9 Sudoku grid
        row: Row index
        col: Column index
        num: Number to place (1-9)
        
    Returns:
        bool: True if the move is valid
    """
    for i in range(9):
        if grid[row][i] == num:
            return False
        if grid[i][col] == num:
            return False
    
    box_row, box_col = 3 * (row // 3), 3 * (col // 3)
    for i in range(box_row, box_row + 3):
        for j in range(box_col, box_col + 3):
            if grid[i][j] == num:
                return False
    
    return True


def generate_unique_puzzle(difficulty='medium'):
    """
    Generate a Sudoku puzzle that has a unique solution.
    
    Args:
        difficulty: 'easy', 'medium', or 'hard'
        
    Returns:
        tuple: (puzzle_grid, solution_grid)
    """
    while True:
        puzzle, solution = generate_sudoku(difficulty)
        
        if count_solutions(puzzle) == 1:
            return puzzle, solution
