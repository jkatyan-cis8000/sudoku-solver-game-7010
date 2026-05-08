"""Main game driver for Sudoku."""

from sudoku.core import is_solved
from sudoku.generator import generate_sudoku
from sudoku.cli import display_grid, get_user_input, check_mistake


def initialize_game(difficulty='medium'):
    """Initialize a new Sudoku game.
    
    Args:
        difficulty: 'easy', 'medium', or 'hard'
        
    Returns:
        tuple: (grid, solution, mistakes, total_moves)
    """
    puzzle, solution = generate_sudoku(difficulty)
    grid = [row[:] for row in puzzle]
    return grid, solution, 0, 0


def process_move(grid, solution, row, col, value):
    """Process a player's move.
    
    Args:
        grid: Current 9x9 grid
        solution: Complete solution grid
        row: Row index (0-8)
        col: Column index (0-8)
        value: Number to place (1-9)
        
    Returns:
        tuple: (success, message, mistakes, is_game_over)
    """
    is_mistake, reason = check_mistake(grid, row, col, value)
    
    if is_mistake:
        return (False, reason, 1, False)
    
    grid[row][col] = value
    
    if is_solved(grid):
        return (True, "Puzzle solved!", 0, True)
    
    return (True, "Move accepted", 0, False)


def get_hint(grid, solution):
    """Provide a hint by revealing a correct value.
    
    Args:
        grid: Current 9x9 grid
        solution: Complete solution grid
        
    Returns:
        tuple: (row, col, value) or None if no hint available
    """
    for r in range(9):
        for c in range(9):
            if grid[r][c] == 0:
                return (r, c, solution[r][c])
    return None


def display_status(mistakes, total_moves):
    """Display current game status.
    
    Args:
        mistakes: Number of mistakes made
        total_moves: Number of valid moves made
    """
    print(f"\nMistakes: {mistakes}, Total moves: {total_moves}")


def game_loop(difficulty='medium'):
    """Run the main game loop.
    
    Args:
        difficulty: 'easy', 'medium', or 'hard'
        
    Returns:
        dict: Game statistics including win status
    """
    print("=== Sudoku Game ===\n")
    
    grid, solution, mistakes, total_moves = initialize_game(difficulty)
    
    while True:
        display_grid(grid)
        display_status(mistakes, total_moves)
        
        user_input = get_user_input()
        
        if user_input is None:
            print("\nGame quit. The solution was:")
            display_grid(solution)
            return {
                'won': False,
                'mistakes': mistakes,
                'total_moves': total_moves,
                'solution_shown': True
            }
        
        row, col, value = user_input
        
        success, message, mistake_add, is_game_over = process_move(
            grid, solution, row, col, value
        )
        
        mistakes += mistake_add
        if success and not is_game_over:
            total_moves += 1
        
        print(f"\n{message}")
        
        if is_game_over:
            print("\n🎉 Congratulations! You solved the puzzle!")
            return {
                'won': True,
                'mistakes': mistakes,
                'total_moves': total_moves,
                'solution_shown': False
            }


def main():
    """Main entry point for the game."""
    game_loop()


if __name__ == "__main__":
    main()
