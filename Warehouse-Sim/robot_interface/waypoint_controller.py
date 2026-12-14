import numpy as np

class WaypointController:
    def __init__(self, waypoints):
        self.waypoints = []
        self.current_index = 0

    def set_waypoints(self, waypoints):
        self.waypoints = waypoints
        self.current_index = 0
    
    def get_next_waypoint(self):
        if self.current_index < len(self.waypoints):
            waypoint = self.waypoints[self.current_index]
            self.current_index += 1
            return waypoint
        else:
            return None

    def has_reached_waypoint(self, position, threshold=0.1):
        if self.current_index == 0:
            return False
        current_waypoint = self.waypoints[self.current_index - 1]
        distance = ((position[0] - current_waypoint[0]) ** 2 + (position[1] - current_waypoint[1]) ** 2) ** 0.5
        return distance < threshold

    def has_reached_angle(self, current_angle, target_angle, threshold=0.1):
        angle_difference = current_angle - target_angle
        angle_difference = np.arctan2(
            np.sin(angle_difference),
            np.cos(angle_difference)
        )
        return abs(angle_difference) < threshold

    def compute_angle_to_waypoint(self, position, waypoint):
        delta_x = waypoint[0] - position[0]
        delta_y = waypoint[1] - position[1]
        return np.arctan2(delta_y, delta_x)