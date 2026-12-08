import sys, termios, tty

M = 20
N = 40

grid = [[' ' for _ in range(N + 2)] for _ in range(M + 2)]
grid[0][0] = grid[0][N + 1] = grid[M + 1][0] = grid[M + 1][N + 1] = '+'
for r in range(1, M + 1):
    grid[r][0] = grid[r][N + 1] = '|'
for c in range(1, N + 1):
    grid[0][c] = grid[M + 1][c] = '='

def print_grid():
    for row in grid:
        print(''.join(row))

# print_grid()

class Snake:
    def __init__(self):
        self.pos = (M // 2, N // 2)
        self.dir = 'UP'

def get_input():
    fd = sys.stdin.fileno()

    snapshot = termios.tcgetattr(fd)
    try:
        tty.setcbreak(fd) # set to read immediate input
        while True:
            ch = sys.stdin.read(1)
            if ch == '\x1b':
                dir = sys.stdin.read(2)
                return dir
            else:
                return ch
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, snapshot)

dirs = {'w': 'UP', 's': 'DOWN', 'a': 'LEFT', 'd': 'RIGHT'}
keys = {'[A': 'UP', '[B': 'DOWN', '[D': 'LEFT', '[C': 'RIGHT'}

def get_next_pos(x, y, curr_dir, turn):
    pass

def start_game():
    snake = Snake()

    while True:
        x, y = snake.pos
        grid[x][y] = '@'

        input = get_input()
        if input.lower() in dirs:
            print(dirs[input.lower()])
        elif input in keys:
            print(keys[input])

start_game()
