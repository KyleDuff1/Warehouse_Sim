import numpy as np
import heapq

class PathFinding:

    def find_destination(self, board):
            for i, k in enumerate(board):
                for j, l in enumerate(k):
                    if l == 1:
                        return [i, j]
    
            return [-1, -1]
    
    def heuristic(self, neighbor, destination):
        return max(abs(destination[0] - neighbor[0]), abs(destination[1] - neighbor[1]))

    def robot_occupied(self, robots, position, timestep):
        for robot in robots:
            if timestep < len(robot):
                if position == robot[timestep]:
                    return True

        return False

    def robot_edge_collision(self, robots, current, neighbor, timestep):
        for robot in robots:
            if timestep < len(robot):
                if robot[timestep - 1] == neighbor and robot[timestep] == current:
                    return True

        return False

    def find_path(self, board, start, destination):
        robots = [
            [(3, 2), (3, 3), (3, 4), (2, 4), (1, 4), (0, 4)]
            ]

        open_set = []
        prev_path = {start: None}
        cost = {start: 0}
        heapq.heappush(open_set, (0, start, 0))

        while open_set:
            _, current, t = heapq.heappop(open_set)

            if current == destination:
                return self.reconstruct_path(prev_path, current)

            i, j = current

            neighbors = [
                (i - 1, j - 1), (i - 1, j), (i - 1, j + 1),
                (i,     j - 1), (i,     j + 1),
                (i + 1, j - 1), (i + 1, j), (i + 1, j + 1)
                ]

            next_t = t + 1

            for neighbor in neighbors:

                ni, nj = neighbor

                if ni < 0 or ni >= board.shape[0]:
                    continue

                if nj < 0 or nj >= board.shape[1]:
                    continue

                if board[ni, nj] == 1 or board[ni, nj] == -1:
                    continue

                if self.robot_occupied(robots, neighbor, next_t):
                    continue

                if self.robot_edge_collision(robots, (i, j), neighbor, next_t):
                    continue

                next_state = (ni, nj)

                dx = ni - i
                dy = nj - j

                if dx != 0 and dy != 0:
                    
                    if (board[i + dx, j] in (1, -1) or
                        board[i, j + dy] in (1, -1)):
                        continue

                tentative_g = cost[current] + 1
                if neighbor in [(i - 1, j - 1), (i - 1, j + 1), (i + 1, j + 1), (i + 1, j - 1)]:
                    tentative_g = cost[current] + 1.4

                if tentative_g < cost.get(next_state, float("inf")):

                    prev_path[next_state] = current
                    cost[next_state] = tentative_g

                    h = self.heuristic(neighbor, destination)
                    f = tentative_g + h

                    heapq.heappush(open_set, (f, next_state, next_t))

        return None

    def reconstruct_path(self, prev_path, current):
        path = [current]

        while current in prev_path:
            current = prev_path[current]
            if current != None:
                path.append(current)

        path.reverse()
        return path