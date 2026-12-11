# run_a_keystone.py
#
# Missions: M13 Keystone Species (30 pts)
# Qualifier (Nov 14): Scored 6 of 6 rounds at the qualifier. Don't break it!
# Owner(s): Asher!
#

from robot import driveBase, attachment


def run():
    # Mission 13
    print('KEYSTONE', 'SPEICES', '???')
    driveBase.settings(straight_speed=400)
    driveBase.straight(765)
    driveBase.turn(45)
    driveBase.straight(200)
    driveBase.straight(-100)
    driveBase.turn(-90)
    attachment.run_angle(500, 500)
    driveBase.straight(-400)
    driveBase.arc(100, angle=45)