# run_4_leaves.py
#
# Missions: M04 Lucky Leaves  (BLUE attachment = check, YELLOW attachment = grab)
# Qualifier (Nov 14): Leaves + bonus 5/6. Run 4 is launched twice per match.
# Owner(s): Brandon
#

from pybricks.parameters import Color, Stop
from pybricks.tools import wait
from robot import driveBase, attachment, colorSensor, INCHES_TO_MM, default_turn_rate


def check():
    driveBase.settings(straight_speed=300)

    # Check the Leaves
    # the second black line has to be alined to the right side of the robot
    driveBase.straight(28 * 25.4)
    driveBase.turn(-45)
    driveBase.straight(5 * 25.4)
    attachment.run_angle(500, -60)
    driveBase.straight(-15)
    wait(1500)
    attachment.run_angle(500, 60, Stop.COAST)
    driveBase.straight(-3 * 25.4)
    driveBase.turn(45)
    driveBase.straight(-28 * 25.4)

    # Grab the Leaves
    # left side set up at second black line
def grab():
    # The main program starts here.
    # the second black line has to be alined to the right side of the robot
    driveBase.settings(straight_speed=400)
    attachment.run_angle(500, -250)
    driveBase.straight(30 * 25.4)
    driveBase.turn(-45)
    driveBase.use_gyro(False)
    driveBase.straight(5 * 25.4)
    driveBase.reset
    driveBase.use_gyro(True)
    driveBase.settings(straight_speed=200)
    driveBase.straight(-5 * 25.4)
    attachment.run_angle(500, 250)
    driveBase.settings(straight_speed=100)
    driveBase.straight(5 * 25.4)
    attachment.run_angle(500, -150)
    driveBase.settings(straight_speed=400)
    driveBase.straight(-3 * 25.4)
    driveBase.turn(45)
    driveBase.straight(-28 * 25.4, then=Stop.COAST)