"""Core Sudoku logic module."""

GRID_SIZE = 9
SUBGRID_SIZE = 3
VALID_DIGITS = set(range(1, 10))


def create_empty_grid():
    """Create a 9x9 empty grid filled with zeros."""
    return [[0 for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]


def is_valid_move(grid, row, col, digit):
    """Check if placing digit at (row, col) is a valid move.
    
    Args:
        grid: 9x9 Sudoku grid
        row: Row index (0-8)
        col: Column index (0-8)
        digit: Digit to place (1-9)
    
    Returns:
        True if the move is valid, False otherwise
    """
    if digit < 1 or digit > 9:
        return False
    
    if grid[row][col] != 0:
        return False
    
    for i in range(GRID_SIZE):
        if grid[row][i] == digit:
            return False
        if grid[i][col] == digit:
            return False
    
    start_row = (row // SUBGRID_SIZE) * SUBGRID_SIZE
    start_col = (col // SUBGRID_SIZE) * SUBGRID_SIZE
    for i in range(start_row, start_row + SUBGRID_SIZE):
        for j in range(start_col, start_col + SUBGRID_SIZE):
            if grid[i][j] == digit:
                return False
    
    return True


def check_row(grid, row):
    """Check if a row is valid (no duplicate digits 1-9).
    
    Args:
        grid: 9x9 Sudoku grid
        row: Row index (0-8)
    
    Returns:
        True if row is valid, False otherwise
    """
    seen = set()
    for col in range(GRID_SIZE):
        digit = grid[row][col]
        if digit != 0:
            if digit in seen:
                return False
            seen.add(digit)
    return True


def check_column(grid, col):
    """Check if a column is valid (no duplicate digits 1-9).
    
    Args:
        grid: 9x9 Sudoku grid
        col: Column index (0-8)
    
    Returns:
        True if column is valid, False otherwise
    """
    seen = set()
    for row in range(GRID_SIZE):
        digit = grid[row][col]
        if digit != 0:
            if digit in seen:
                return False
            seen.add(digit)
    return True


def check_subgrid(grid, row, col):
    """Check if a 3x3 subgrid is valid (no duplicate digits 1-9).
    
    Args:
        grid: 9x9 Sudoku grid
        row: Row index within subgrid (0-8)
        col: Column index within subgrid (0-8)
    
    Returns:
        True if subgrid is valid, False otherwise
    """
    start_row = (row // SUBGRID_SIZE) * SUBGRID_SIZE
    start_col = (col // SUBGRID_SIZE) * SUBGRID_SIZE
    seen = set()
    for i in range(start_row, start_row + SUBGRID_SIZE):
        for j in range(start_col, start_col + SUBGRID_SIZE):
            digit = grid[i][j]
            if digit != 0:
                if digit in seen:
                    return False
                seen.add(digit)
    return True


def is_grid_complete(grid):
    """Check if the grid is completely filled (no zeros).
    
    Args:
        grid: 9x9 Sudoku grid
    
    Returns:
        True if grid is complete, False otherwise
    """
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            if grid[row][col] == 0:
                return False
    return True


def is_grid_valid(grid):
    """Check if the entire grid is valid (all rows, columns, subgrids are valid).
    
    Args:
        grid: 9x9 Sudoku grid
    
    Returns:
        True if grid is valid, False otherwise
    """
    for i in range(GRID_SIZE):
        if not check_row(grid, i):
            return False
        if not check_column(grid, i):
            return False
    
    for row in range(0, GRID_SIZE, SUBGRID_SIZE):
        for col in range(0, GRID_SIZE, SUBGRID_SIZE):
            if not check_subgrid(grid, row, col):
                return False
    
    return True


def is_solved(grid):
    """Check if the grid is completely solved (complete and valid).
    
    Args:
        grid: 9x9 Sudoku grid
    
    Returns:
        True if grid is solved, False otherwise
    """
    if not is_grid_complete(grid):
        return False
    return is_grid_valid(grid)
