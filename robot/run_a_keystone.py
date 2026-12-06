# run_a_keystone.py
#
# Missions: M13 Keystone Species (30 pts)
# Qualifier (Nov 14): Scored 6 of 6 rounds at the qualifier. Don't break it!
# Owner(s): Asher!
#

from robot import driveBase
from robot import attachment

def run():
    # Mission 13
    print('alto' '_' 'sax')
    driveBase.settings(straight_speed=400)
    driveBase.straight(765)
    driveBase.turn(45)
    driveBase.straight(200)
    driveBase.straight(-100)
    driveBase.turn(-45)
    attachment.run_angle(500, 720)
    driveBase.turn(30)
    driveBase.straight(100)
    attachment.run_angle(-500, 570)
    driveBase.straight(-100)
    driveBase.straight(-200)
    driveBase.turn(-60)
    driveBase.straight(-650)