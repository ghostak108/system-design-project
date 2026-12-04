#!/usr/bin/env pybricks-micropython
from pybricks.ev3devices import Motor, UltrasonicSensor
from pybricks.parameters import Port
from pybricks.robotics import DriveBase
from pybricks.tools import wait
from robot_logic import path_is_clear


left_motor = Motor(Port.D)
right_motor = Motor(Port.A)
ultrasonic_sensor = UltrasonicSensor(Port.S3)
robot = DriveBase(left_motor, right_motor, wheel_diameter=55.5, axle_track=145)


def move_gerade():
    robot.drive(-150, 0)
    wait(100)


def main():
    while True:
        if path_is_clear(ultrasonic_sensor.distance()):
            move_gerade()
        else:
            robot.drive(0, 0)
            print("Hindernis erkannt! Roboter stoppt.")
            break


if __name__ == "__main__":
    main()
