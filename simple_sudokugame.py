import random

def print_grid(grid):
    """Prints the current Sudoku grid"""
    for row in grid:
        print(" ".join(str(num) if num != 0 else "." for num in row))

def main():
    # Simple 4x4 Sudoku for simplicity
    solution = [
        [1, 2, 3, 4],
        [3, 4, 1, 2],
        [2, 1, 4, 3],
        [4, 3, 2, 1]
    ]
    
    # Start with an empty grid
    grid = [
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0]
    ]
    
    print("Welcome to Simple Sudoku! Fill the grid 4x4.")
    
    # Loop until solved
    while grid != solution:
        # Pick a random empty cell
        empty_cells = [(r, c) for r in range(4) for c in range(4) if grid[r][c] == 0]
        if not empty_cells:
            break
        row, col = random.choice(empty_cells)
        
        print("\nCurrent Sudoku grid:")
        print_grid(grid)
        
        # Ask user for input
        try:
            num = int(input(f"Enter a number for row {row+1}, column {col+1} (1-4): "))
        except ValueError:
            print("Please enter a valid number!")
            continue
        
        # Check input
        if 1 <= num <= 4:
            if num == solution[row][col]:
                print("Correct! ✅")
                grid[row][col] = num
            else:
                print("Wrong number! Try again. ❌")
        else:
            print("Number must be between 1 and 4.")
    
    print("\nCongratulations! You completed the Sudoku puzzle! 🎉")
    print_grid(grid)

if __name__ == "__main__":
    main()
