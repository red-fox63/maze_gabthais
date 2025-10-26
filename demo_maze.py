#!/usr/bin/env python3
"""
Demo script showing how to use the generate_maze function.
"""

import random
from maze_gabthais import generate_maze


def print_maze(maze):
    """Print a maze in a readable format."""
    symbols = {0: '█', 1: ' ', 2: 'S', 3: 'E'}
    
    for row in maze:
        print(''.join(symbols[cell] for cell in row))
    print()


def main():
    """Demonstrate the generate_maze function."""
    print("Maze Generation Demo")
    print("=" * 50)
    
    # Create a random object with fixed seed for reproducible results
    random_obj = random.Random(42)
    
    # Generate mazes of different sizes
    for size in [5, 7, 9]:
        print(f"\nMaze of size {size}x{size}:")
        print("-" * 20)
        maze = generate_maze(size, random_obj)
        print_maze(maze)
    
    # Show that different seeds produce different mazes
    print("Different seeds produce different mazes:")
    print("-" * 40)
    
    for seed in [123, 456, 789]:
        random_obj = random.Random(seed)
        maze = generate_maze(15, random_obj)
        print(f"Seed {seed}:")
        print_maze(maze)


if __name__ == "__main__":
    main()
