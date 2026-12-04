#!/usr/bin/env pybricks-micropython
from pybricks.ev3devices import Motor, ColorSensor, UltrasonicSensor
from pybricks.parameters import Port
from pybricks.robotics import DriveBase
from pybricks.tools import wait
from robot_logic import path_is_clear


right_motor = Motor(Port.A)
left_motor = Motor(Port.D)
sensor_right = ColorSensor(Port.S2)
sensor_center = ColorSensor(Port.S4)
sensor_left = ColorSensor(Port.S1)
ultrasonic_sensor = UltrasonicSensor(Port.S3)
robot = DriveBase(left_motor, right_motor, wheel_diameter=55.5, axle_track=145)


def move_links():
    robot.turn(-20)


def move_gerade():
    robot.drive(-150, 0)
    wait(200)


def move_rechts():
    robot.turn(20)


def wenden():
    robot.turn(180)


BLACK_VALUE = sensor_center.reflection()
WHITE_VALUE = (sensor_left.reflection() + sensor_right.reflection()) / 2
THRESHOLD = (BLACK_VALUE + WHITE_VALUE) / 2
def is_on_black_line(sensor_value, threshold=None):
    if threshold is None:
        threshold = THRESHOLD
    return sensor_value <= threshold  # True, wenn der Wert unter der Schwelle liegt (auf Schwarz)


def ausnahme(threshold):
    return threshold + 10


on_line_status = {}


# Hauptprogramm
def linienauswertung(threshold=None):
    global on_line_status
    sensor_values = {
        "right": sensor_right.reflection(),
        "center": sensor_center.reflection(),
        "left": sensor_left.reflection()
    }

    on_line_status = {
        "right": is_on_black_line(sensor_values["right"], threshold),
        "center": is_on_black_line(sensor_values["center"], threshold),
        "left": is_on_black_line(sensor_values["left"], threshold)
    }

    print("Sensorwerte:", sensor_values)
    print("Linienstatus (True = auf der Linie, False = nicht auf der Linie):", on_line_status)


def fahren():
    while path_is_clear(ultrasonic_sensor.distance()):
        linienauswertung()
        if on_line_status["center"] and not on_line_status["right"] and not on_line_status["left"]:
            move_gerade()

        elif on_line_status["right"] and on_line_status["center"] and not on_line_status["left"]:  # rechtskurve
            move_rechts()
        elif on_line_status["right"] and not on_line_status["center"] and not on_line_status["left"]:  # korrektur rechts
            move_rechts()
        elif on_line_status["left"] and on_line_status["center"] and not on_line_status["right"]:  # linkskurve
            move_links()
        elif on_line_status["left"] and not on_line_status["center"] and not on_line_status["right"]:  # korrektur links
            move_links()
        elif not on_line_status["left"] and not on_line_status["center"] and not on_line_status["right"]:  # "Fall 3x weiß --> wenden oder lücke"
            robot.drive(40, 0)
            wait(2000)
            temporary_threshold = ausnahme(THRESHOLD)
            linienauswertung(temporary_threshold)
            if not on_line_status["left"] and not on_line_status["center"] and not on_line_status["right"]:  # immernoch weiß --> wenden
                wenden()
            else:
                continue
        else:
            robot.drive(0, 0)
    robot.drive(0, 0)


def warten():
    while not path_is_clear(ultrasonic_sensor.distance()):
        wait(1000)


if __name__ == "__main__":
    while True:
        fahren()
        warten()
