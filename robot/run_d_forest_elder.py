from robot import driveBase, attachment
from pybricks.hubs import PrimeHub
from pybricks.parameters import Direction, Port, Stop
from pybricks.pupdevices import ColorSensor, Motor
from pybricks.robotics import DriveBase


def run():
    # The main program starts here.
    print('Py.py')
    driveBase.settings(straight_speed=400)
    driveBase.straight(640)
    attachment.run_angle(500, 500)
    driveBase.turn(20)
    driveBase.straight(10)
    attachment.run_angle(500, -500)
    driveBase.straight(-350)
    driveBase.turn(-45)
    driveBase.straight(-500)
