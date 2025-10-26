def hello_world():
    """A simple function that returns a greeting."""
    return "Hello, World!"


def add_numbers(a, b):
    """Add two numbers together."""
    return a + b


def generate_maze(n, random_obj):
    """
    Generate a maze of size n x n using a random object.
    
    Args:
        n (int): Size of the maze (n x n grid)
        random_obj: Random object with methods like random(), choice(), etc.
    
    Returns:
        list: 2D list representing the maze where:
              - 0 represents walls
              - 1 represents paths
              - 2 represents start position
              - 3 represents end position
    
    Raises:
        ValueError: If n is less than 3
        TypeError: If random_obj doesn't have required methods
    """
    if not isinstance(n, int) or n < 3:
        raise ValueError("n must be an integer >= 3")
    
    if not hasattr(random_obj, 'random') or not hasattr(random_obj, 'choice'):
        raise TypeError("random_obj must have 'random' and 'choice' methods")
    
    # Initialize maze with walls (0)
    maze = [[0 for _ in range(n)] for _ in range(n)]
    
    # Create a simple maze pattern using recursive backtracking
    def carve_path(x, y):
        """Carve paths in the maze using recursive backtracking."""
        maze[y][x] = 1  # Mark as path
        
        # Define directions (up, down, left, right)
        directions = [(0, -2), (0, 2), (-2, 0), (2, 0)]
        random_obj.shuffle(directions) if hasattr(random_obj, 'shuffle') else None
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            # Check bounds
            if 0 <= nx < n and 0 <= ny < n and maze[ny][nx] == 0:
                # Carve wall between current and next cell
                maze[y + dy//2][x + dx//2] = 1
                carve_path(nx, ny)
    
    # Start carving from a random odd position
    start_x = random_obj.choice(range(1, n, 2))
    start_y = random_obj.choice(range(1, n, 2))
    carve_path(start_x, start_y)
    
    # Set start and end positions
    maze[1][1] = 2  # Start position
    maze[n-2][n-2] = 3  # End position
    
    return maze
