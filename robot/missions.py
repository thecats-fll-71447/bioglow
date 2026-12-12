# missions.py -- every run on the menu, in match order.
# To add a run: write its run file, import it here, add one row.
from pybricks.parameters import Color
from robot import MissionNotDefined

import run_a_keystone, run_b_fungus, run_c_city, run_1_drone
import run_3_rock, run_4_leaves, run_9_vine_roots, run_seeds, run_d_forest_elder, run_c_v2, run_5_root

MISSIONS = [
    # menu    color         code to run
    ["A",     None,         run_a_keystone.run],
    ["B",     None,         run_b_fungus.run],
    ["C",     None,         run_c_v2.run],
    #["D",     None,         run_c_v2.run],
    ["1",     None,         run_1_drone.run],
    ["2",     Color.RED,    run_3_rock.run],
    ["2",     Color.BLUE,   run_4_leaves.check],
    ["2",     Color.YELLOW, run_4_leaves.grab],
    ["2",     Color.GREEN,  run_9_vine_roots.run],
    ["2",     Color.WHITE,  run_seeds.run],
    ["3",     Color.WHITE,  run_5_root.run]
]

def get_selection_list():
    selection_list = []
    for row in MISSIONS:
        menu_item = row[0]
        if menu_item not in selection_list:
            selection_list.append(menu_item)
    return selection_list

def execute_mission(selection, color):
    mission_to_run = None
    for row in MISSIONS:
        if row[0] == selection and (
            row[1] is None or (color is not None and row[1] == color)
        ):
            mission_to_run = row[2]
            break

    if not mission_to_run:
        MissionNotDefined()
        return
    return mission_to_run()