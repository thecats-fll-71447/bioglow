# run_3_rock.py  --  menu selection "2" (RED attachment)
#
# Missions: M03 Flip the Rock  (needs the RED attachment)
# Qualifier (Nov 14): Flag 6/6, rock-returned bonus 5/6.
# Owner(s): Brandon
#

from robot import driveBase, attachment
from pybricks.tools import wait


def run():
    driveBase.settings(straight_speed=400)
    driveBase.straight(1000)
    attachment.dc(-100)
    wait(1000)
    attachment.stop()
    driveBase.straight(-1000)
