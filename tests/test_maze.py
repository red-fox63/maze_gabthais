import pytest
import random
from unittest.mock import Mock
from maze_gabthais import hello_world, add_numbers, generate_maze


def test_hello_world():
    """Test the hello_world function."""
    assert hello_world() == "Hello, World!"


def test_add_numbers():
    """Test the add_numbers function."""
    assert add_numbers(2, 3) == 5
    assert add_numbers(-1, 1) == 0
    assert add_numbers(0, 0) == 0


class TestGenerateMaze:
    """Test the generate_maze function."""
    
    def test_generate_maze_basic_functionality(self):
        """Test basic maze generation with valid inputs."""
        random_obj = random.Random(42)  # Fixed seed for reproducible tests
        maze = generate_maze(5, random_obj)
        
        # Check maze dimensions
        assert len(maze) == 5
        assert all(len(row) == 5 for row in maze)
        
        # Check that maze contains expected values
        flat_maze = [cell for row in maze for cell in row]
        assert all(cell in [0, 1, 2, 3] for cell in flat_maze)
        
        # Check start and end positions exist
        assert any(2 in row for row in maze)  # Start position (2)
        assert any(3 in row for row in maze)  # End position (3)
    
    def test_generate_maze_different_sizes(self):
        """Test maze generation with different sizes."""
        random_obj = random.Random(123)
        
        # Test various valid sizes
        for size in [3, 5, 7, 9, 11]:
            maze = generate_maze(size, random_obj)
            assert len(maze) == size
            assert all(len(row) == size for row in maze)
    
    def test_generate_maze_start_end_positions(self):
        """Test that start and end positions are correctly placed."""
        random_obj = random.Random(456)
        maze = generate_maze(7, random_obj)
        
        # Start should be at (1, 1)
        assert maze[1][1] == 2
        
        # End should be at (n-2, n-2)
        assert maze[5][5] == 3  # For n=7, end is at (5, 5)
    
    def test_generate_maze_reproducibility(self):
        """Test that same random seed produces same maze."""
        random_obj1 = random.Random(789)
        random_obj2 = random.Random(789)
        
        maze1 = generate_maze(5, random_obj1)
        maze2 = generate_maze(5, random_obj2)
        
        assert maze1 == maze2
    
    def test_generate_maze_different_seeds(self):
        """Test that different seeds produce different mazes."""
        random_obj1 = random.Random(111)
        random_obj2 = random.Random(222)
        
        maze1 = generate_maze(5, random_obj1)
        maze2 = generate_maze(5, random_obj2)
        
        # While not guaranteed, different seeds should likely produce different mazes
        # We'll check that at least some cells are different
        differences = sum(1 for i in range(5) for j in range(5) 
                         if maze1[i][j] != maze2[i][j])
        assert differences > 0
    
    def test_generate_maze_invalid_size_too_small(self):
        """Test that ValueError is raised for n < 3."""
        random_obj = random.Random()
        
        with pytest.raises(ValueError, match="n must be an integer >= 3"):
            generate_maze(2, random_obj)
        
        with pytest.raises(ValueError, match="n must be an integer >= 3"):
            generate_maze(1, random_obj)
        
        with pytest.raises(ValueError, match="n must be an integer >= 3"):
            generate_maze(0, random_obj)
    
    def test_generate_maze_invalid_size_negative(self):
        """Test that ValueError is raised for negative n."""
        random_obj = random.Random()
        
        with pytest.raises(ValueError, match="n must be an integer >= 3"):
            generate_maze(-1, random_obj)
    
    def test_generate_maze_invalid_size_non_integer(self):
        """Test that ValueError is raised for non-integer n."""
        random_obj = random.Random()
        
        with pytest.raises(ValueError, match="n must be an integer >= 3"):
            generate_maze(3.5, random_obj)
        
        with pytest.raises(ValueError, match="n must be an integer >= 3"):
            generate_maze("5", random_obj)
    
    def test_generate_maze_invalid_random_object(self):
        """Test that TypeError is raised for invalid random object."""
        # Test with object that has no required methods
        invalid_random = object()
        
        with pytest.raises(TypeError, match="random_obj must have 'random' and 'choice' methods"):
            generate_maze(5, invalid_random)
        
        # Test with object that has only one required method
        partial_random = Mock()
        partial_random.random = lambda: 0.5
        # Missing 'choice' method
        
        with pytest.raises(TypeError):
            generate_maze(5, partial_random)
    
    def test_generate_maze_with_mock_random(self):
        """Test maze generation with a mock random object."""
        mock_random = Mock()
        mock_random.choice.side_effect = lambda x: x[0]  # Always return first element
        mock_random.shuffle.side_effect = lambda x: None  # Do nothing
        
        maze = generate_maze(5, mock_random)
        
        # Verify the maze was generated
        assert len(maze) == 5
        assert all(len(row) == 5 for row in maze)
        
        # Verify mock methods were called
        assert mock_random.choice.called
        assert mock_random.shuffle.called
    
    def test_generate_maze_path_connectivity(self):
        """Test that the maze has some path connectivity."""
        random_obj = random.Random(999)
        maze = generate_maze(7, random_obj)
        
        # Count path cells (value 1)
        path_cells = sum(1 for row in maze for cell in row if cell == 1)
        
        # Should have reasonable number of path cells (not all walls)
        assert path_cells > 0
        assert path_cells < 49  # Not all cells should be paths
    
    def test_generate_maze_boundary_conditions(self):
        """Test maze generation at boundary conditions."""
        random_obj = random.Random()
        
        # Test minimum valid size
        maze = generate_maze(3, random_obj)
        assert len(maze) == 3
        # For n=3, start and end are at the same position, so end overwrites start
        assert maze[1][1] == 3  # End position (overwrites start)
    
    def test_generate_maze_large_size(self):
        """Test maze generation with larger size."""
        random_obj = random.Random(555)
        maze = generate_maze(15, random_obj)
        
        assert len(maze) == 15
        assert all(len(row) == 15 for row in maze)
        assert maze[1][1] == 2  # Start
        assert maze[13][13] == 3  # End
