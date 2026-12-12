# run_9_vine_roots.py
#
# Missions: M08 Tangled + M05 Reaching Roots
# Qualifier (Nov 14): Vine 4/6, roots 3/6 (only 1 complete). Biggest place to gain points.
# Owner(s): Brandon/Konrad   <- put your name here!
#

from pybricks.parameters import Stop
from pybricks.tools import wait
from robot import driveBase, attachment, INCHES_TO_MM, DriveToWall, TurnToLoad


def run():
    driveBase.settings(straight_speed=400)
    driveBase.straight(650)
    driveBase.turn(90)
    driveBase.straight(400)
    driveBase.turn(-90)
    driveBase.straight(100)
    attachment.dc(-75)
    wait(300)
    attachment.dc(0)
    driveBase.use_gyro(False)
    driveBase.straight(-150, then=Stop.COAST)
    attachment.dc(-75)
    wait(300)
    attachment.dc(0)
    driveBase.turn(-85, then=Stop.COAST)
    driveBase.straight(1000, then=Stop.COAST)

# def oldrun():
#     driveBase.settings(straight_speed=300)
#     # Mission 8

#     DriveToWall(-200, 30)
#     driveBase.straight(570)
#     driveBase.turn(90)
#     driveBase.straight(315)
#     driveBase.turn(-90)
#     #driveBase.turn()
#     driveBase.straight(240)
#     driveBase.straight(-200)
#     driveBase.turn(-90)
#     TurnToLoad(200,-0,90)
#     driveBase.straight(11*INCHES_TO_MM)
#     driveBase.turn(85)
#     driveBase.straight(12*INCHES_TO_MM)
#     driveBase.straight(-3.5*INCHES_TO_MM)
#     # first smack
#     wait(200)
#     # back up
#     driveBase.straight(-50)
#     #attachment.run_angle(speed=300, rotation_angle=180, then=Stop.COAST, wait=False)
#     driveBase.turn(angle=-90)
#     driveBase.settings(straight_speed=450)
#     driveBase.use_gyro(False)
#     driveBase.straight(600)
#     attachment.dc(100)
#     wait(100)
#     attachment.dc(0)
