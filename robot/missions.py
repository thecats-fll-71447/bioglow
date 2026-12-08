# missions.py -- every run on the menu, in match order.
# To add a run: write its run file, import it here, add one row.
from pybricks.parameters import Color

import run_a_keystone, run_b_fungus, run_c_city, run_1_drone
import run_3_rock, run_4_leaves, run_9_vine_roots, run_seeds, run_d_forest_elder

MISSIONS = [
    # menu    color         code to run              scores          owner
    ["A",     None,         run_a_keystone.run,      "M13",          "Asher"],
    ["B",     None,         run_b_fungus.run,        "M06 M07 M11",  "Asher"],
    ["C",     None,         run_c_city.run,          "M15",          "Asher"],
    ["D",     None,         run_d_forest_elder.run,  "M12,M13",      "Asher"],
    ["1",     None,         run_1_drone.run,         "M01",          "Brandon"],
    ["2",     Color.RED,    run_3_rock.run,          "M03",          "Brandon"],
    ["2",     Color.BLUE,   run_4_leaves.check,      "M04 check",    "Brandon"],
    ["2",     Color.YELLOW, run_4_leaves.grab,       "M04 grab",     "Brandon"],
    ["2",     Color.GREEN,  run_9_vine_roots.run,    "M08 M05",      "Brandon/Konrad"],
    ["2",     Color.WHITE,  run_seeds.run,           "M02",          "Brandon"]
]

def get_selection_list():
    selection_list = []
    for row in MISSIONS:
        menu_item = row[0]
        if menu_item not in selection_list:
            selection_list.append(menu_item)
    return selection_list

def get_code_to_run(selection, color):
    selections = [sublist for sublist in MISSIONS if sublist[0] == selection]
    mission_to_run = [sublist for sublist in MISSIONS if sublist[1] == color]
    return mission_to_run[0][2]()