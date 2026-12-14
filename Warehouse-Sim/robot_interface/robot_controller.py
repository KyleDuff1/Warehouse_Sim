from robot_interface.waypoint_controller import WaypointController
import rclpy
import numpy as np

class RobotController:
    def __init__(self, robot, waypoint_controller):
        self.robot = robot
        self.waypoint_controller = waypoint_controller

    def send_robot(self, waypoints):
        self.waypoint_controller.set_waypoints(waypoints)

        while self.robot.get_position() is None:
            rclpy.spin_once(self.robot, timeout_sec=0.1)

        waypoint = self.waypoint_controller.get_next_waypoint()

        while waypoint is not None:
            waypoint_angle = self.waypoint_controller.compute_angle_to_waypoint(self.robot.get_position(), waypoint)
            while not self.waypoint_controller.has_reached_angle(self.robot.get_orientation(), waypoint_angle):
                self.robot.send_velocity(0.0, self.compute_angle_velocity(self.robot.get_orientation(), waypoint_angle))

                rclpy.spin_once(self.robot, timeout_sec=0.1)

            self.robot.send_velocity(0.0, 0.0)

            while not self.waypoint_controller.has_reached_waypoint(self.robot.get_position(), waypoint):
                self.robot.send_velocity(0.5, 0.0)
                rclpy.spin_once(self.robot, timeout_sec=0.1)

            self.robot.send_velocity(0.0, 0.0)

            waypoint = self.waypoint_controller.get_next_waypoint()

    def compute_angle_velocity(self, current_angle, target_angle):

        angle_difference = target_angle - current_angle

        angle_difference = np.arctan2(
            np.sin(angle_difference),
            np.cos(angle_difference)
        )

        if angle_difference > 0:
            return 0.5
        elif angle_difference < 0:
            return -0.5
        else:
            return 0.0