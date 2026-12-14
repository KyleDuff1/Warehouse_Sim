
class RobotState:
    def __init__(self, position, orientation):
        self.x = position[0]
        self.y = position[1]
        self.yaw = orientation
        self.status = "idle"
        self.waypoint = None
        
    def __repr__(self):
        return f"RobotState(x={self.x}, y={self.y}, yaw={self.yaw})"

    def update_position(self, position):
        self.x = position[0]
        self.y = position[1]

    def update_orientation(self, orientation):
        self.yaw = orientation

    def update_status(self, status):
        self.status = status

    def set_waypoint(self, waypoint):
        self.waypoint = waypoint

    def get_position(self):
        return (self.x, self.y)

    def get_orientation(self):
        return self.yaw

    def get_status(self):
        return self.status

    def get_waypoint(self):
        return self.waypoint