# missions.py -- every run on the menu, in match order.
# To add a run: write its run file, import it here, add one row.
from pybricks.parameters import Color
from robot import MissionNotDefined

import run_a_keystone, run_b_fungus, run_c_city, run_1_drone
import run_3_rock, run_4_leaves, run_9_vine_roots, run_seeds, run_d_forest_elder, run_c_v2, run_5_root

MISSIONS = [
    # menu    color         code to run              scores          owner
    ["A",     None,         run_a_keystone.run,      "M13",          "Asher"],
    ["B",     None,         run_b_fungus.run,        "M06 M07 M11",  "Asher"],
    ["C",     None,         run_c_city.run,          "M15",          "Asher"],
    ["D",     None,         run_c_v2.run,  "M12,M13",      "Asher"],
    ["1",     None,         run_1_drone.run,         "M01",          "Brandon"],
    ["2",     Color.RED,    run_3_rock.run,          "M03",          "Brandon"],
    ["2",     Color.BLUE,   run_4_leaves.check,      "M04 check",    "Brandon"],
    ["2",     Color.YELLOW, run_4_leaves.grab,       "M04 grab",     "Brandon"],
    ["2",     Color.GREEN,  run_9_vine_roots.run,    "M08 M05",      "Brandon/Konrad"],
    ["2",     Color.WHITE,  run_seeds.run,           "M02",          "Brandon"],
    ["3",     Color.WHITE,  run_5_root.run,          "M03",          "Brandon"]
]

def get_selection_list():
    selection_list = []
    for row in MISSIONS:
        menu_item = row[0]
        if menu_item not in selection_list:
            selection_list.append(menu_item)
    return selection_list

def execute_mission(selection, color):
    mission_to_run = [
        row for row in MISSIONS
        if row[0] == selection and (
            row[1] is None or (color is not None and row[1] == color)
        )
    ]
    if not mission_to_run:
        MissionNotDefined()
        return
    return mission_to_run[0][2]()