import random

class MazeGenerator:
    def __init__(
        self,
        width: int,
        height: int,
        seed: int | None = None,
    ) -> None:
        """Initialize the maze generator."""
        self.width= width
        self.height= height
        self.random = random.Random(seed)
        self.maze = [
            [15 for _ in range(width)]
            for _ in range(height)
        ]

        self.visited = [
            [False for _ in range(width)]
            for _ in range(height)
        ]

    def is_inside(self, x: int, y: int) -> bool:
        """Return whether the cell is inside the maze."""
        if (x>= 0 and x< self.width and y>= 0 and y< self.height):
            return True
        return False

    def get_neighbors(self, x: int, y: int) -> list[tuple[int, int]]:
        """Return the valid neighboring cells."""
        neighbors = []
        if self.is_inside(x,y - 1):  #NORTH
            neighbors.append((x,y - 1))
        if self.is_inside(x + 1,y):  #East
            neighbors.append((x + 1,y))
        if self.is_inside(x,y + 1):  #South
            neighbors.append((x,y + 1))
        if self.is_inside(x - 1,y):  #West
            neighbors.append((x - 1,y))
        return neighbors

    def remove_wall(
    self, x: int, y: int, nx: int, ny: int
    ) -> None:
        """Remove the wall between two neighboring cells."""
        if(ny == y - 1 and nx == x):
            self.maze[y][x] = self.maze[y][x] & ~1
            self.maze[ny][nx] = self.maze[ny][nx] & ~ 4
        if(ny ==y and nx == x+1):
            self.maze[y][x] = self.maze[y][x] & ~ 2
            self.maze[ny][nx] = self.maze[ny][nx] & ~8
        if(ny == y + 1 and nx == x):
            self.maze[y][x] = self.maze[y][x] & ~ 4
            self.maze[ny][nx] = self.maze[ny][nx] & ~ 1
        if(ny == y and nx == x - 1):
            self.maze[y][x] = self.maze[y][x] & ~ 8
            self.maze[ny][nx] = self.maze[ny][nx] & ~ 2

    def get_unvisited_neighbors(
    self, x: int, y: int
) -> list[tuple[int, int]]:
        """Return neighboring cells that have not been visited."""
        unvisited = []
        for nx, ny in self

    def generate(self) -> None:
        """Generate the maze."""

    def get_maze(self) -> list[list[int]]:
        """Return the maze structure."""

    def solve(self) -> list[str]:
        """Return the shortest path."""