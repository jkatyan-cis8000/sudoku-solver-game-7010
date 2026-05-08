from sudoku.core import is_valid_move, is_grid_complete, is_solved
from sudoku.generator import generate_sudoku


def display_grid(grid):
    """
    Display the Sudoku grid in a readable format.
    
    Args:
        grid: 9x9 Sudoku grid (list of lists)
    """
    print("\n   0 1 2   3 4 5   6 7 8")
    print("  +-------+-------+-------+")
    
    for r in range(9):
        row_str = f"{r} |"
        for c in range(9):
            val = grid[r][c]
            row_str += f" {val if val != 0 else '.'}"
            if (c + 1) % 3 == 0:
                row_str += " |"
        print(row_str)
        if (r + 1) % 3 == 0:
            print("  +-------+-------+-------+")


def get_user_input():
    """
    Get user input for cell selection and value.
    
    Returns:
        tuple: (row, col, value) or None if invalid
    """
    try:
        user_input = input("\nEnter row,col,value (e.g., 1,2,5) or 'q' to quit: ").strip()
        
        if user_input.lower() == 'q':
            return None
        
        parts = user_input.split(',')
        if len(parts) != 3:
            print("Invalid format. Use: row,col,value")
            return None
        
        row, col, value = int(parts[0]), int(parts[1]), int(parts[2])
        
        if not (0 <= row <= 8 and 0 <= col <= 8 and 1 <= value <= 9):
            print("Invalid values. Row/col: 0-8, Value: 1-9")
            return None
        
        return (row, col, value)
    
    except ValueError:
        print("Invalid input. Use numbers only.")
        return None


def check_mistake(grid, row, col, value):
    """
    Check if placing a value at the given position is a mistake.
    
    Args:
        grid: Current 9x9 grid
        row: Row index
        col: Column index
        value: Number to check (1-9)
        
    Returns:
        tuple: (is_mistake, reason)
    """
    if grid[row][col] != 0:
        return (True, "Cell already filled")
    
    if not is_valid_move(grid, row, col, value):
        return (True, f"Value {value} conflicts with existing numbers in row, column, or 3x3 box")
    
    return (False, None)


def get_hint(grid, solution):
    """
    Provide a hint by revealing a correct value.
    
    Args:
        grid: Current 9x9 grid
        solution: Complete solution grid
        
    Returns:
        tuple: (row, col, value) of hint or None if grid full
    """
    for r in range(9):
        for c in range(9):
            if grid[r][c] == 0:
                return (r, c, solution[r][c])
    return None


def play_sudoku():
    """
    Main game loop for CLI Sudoku.
    """
    print("=== Sudoku Game ===")
    
    puzzle, solution = generate_sudoku('medium')
    grid = [row[:] for row in puzzle]
    
    mistakes = 0
    total_moves = 0
    
    while True:
        display_grid(grid)
        
        if is_solved(grid):
            print("\n🎉 Congratulations! You solved the puzzle!")
            print(f"Total moves: {total_moves}, Mistakes: {mistakes}")
            break
        
        user_input = get_user_input()
        
        if user_input is None:
            print("\nGame quit. The solution was:")
            display_grid(solution)
            break
        
        row, col, value = user_input
        
        is_mistake, reason = check_mistake(grid, row, col, value)
        
        if is_mistake:
            mistakes += 1
            print(f"❌ Mistake! {reason}")
            print(f"Mistakes so far: {mistakes}")
        else:
            grid[row][col] = value
            total_moves += 1
            print("✓ Move accepted")
            
            if is_solved(grid):
                display_grid(grid)
                print("\n🎉 Congratulations! You solved the puzzle!")
                print(f"Total moves: {total_moves}, Mistakes: {mistakes}")
                break


if __name__ == "__main__":
    play_sudoku()
