import numpy as np
from robot_pathing.path_finding import PathFinding

def create_warehouse():
    return np.array([
        [0, -1, 0, -1, 0, -1, 0],
        [0, -1, 0, -1, 0, -1, 0],
        [0, -1, 0, -1, 0, -1, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
    ])

pf = PathFinding()

board = create_warehouse()

path = pf.find_path(board, (4, 0), (0, 6))

print(path)

for i, step in enumerate(path):
    board[step] = i

for i, step in enumerate([(4, 5), (4, 4), (3, 3), (3, 2), (3, 1), (3, 0), (2, 0), (1, 0), (0, 0)]):
    board[step] = i

print(board)