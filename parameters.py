from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *
#Default Parameters

Parameters = {"~ AbsoluteMove": {"x_mm": 0.0, "y_mm": 0.0}, 
              "~ AbsoluteMoveAsync": {"x_mm": 0.0, "y_mm": 0.0},
              "~ GetActiveProfile": None,
              "~ GetConfig": None, 
              "~ GetDefaultConfig": None,
              "~ GetHomingParameters": None,
              "~ GetMotionScaling": None,
              "~ GetMoveProfileTpz": {"name": ""},
              "~ GetPosition": None,
              "~ Home": None,
              "~ HomeAsync": None, 
              "~ MoveToSensor": {"sensorid": 0, "level": 0, "x_mm": 0.0, "y_mm": 0.0}, 
              "~ RelativeMove": {"x_mm": 0.0, "y_mm": 0.0},
              "~ RelativeMoveAsync": {"x_mm": 0.0, "y_mm": 0.0},
              "~ SetActiveProfile": {"profile_id": "tpz0"},
              "~ SetConfig": {"full_steps_per_rev": "", "motor_max_current": "", "encoder_lines": "", "move_current": "", "hold_current": "", "hold_delay": "", "idle_delay": "", "slip_threshold": "", "belt_pitch_mm": "", "n_pulley_teeth": ""},
              "~ SetDefaultConfig": {"full_steps_per_rev": "", "motor_max_current": "", "encoder_lines": "", "move_current": "", "hold_current": "", "hold_delay": "", "idle_delay": "", "slip_threshold": "", "belt_pitch_mm": "", "n_pulley_teeth": ""},
              "~ SetHomingParam": {"fast_profile": "fshm", "slow_profile": "slhm", "y_first": 1, "y_origin_back": 0, "x_origin_back": 0, "x_range": 400, "y_range": 750, "x_offset": 0, "y_offset": 0, "x_initial": 0, "y_initial": 0},
              "~ SetHomingParamAndHome": {"fast_profile": "fshm", "slow_profile": "slhm", "y_first": 1, "y_origin_back": 0, "x_origin_back": 0, "x_range": 400, "y_range": 750, "x_offset": 0, "y_offset": 0, "x_initial": 0, "y_initial": 0},
              "~ SetMotionScaling": {"n_pulley_teeth": 16, "belt_pitch_mm": 5.0},
              "~ SetMoveProfileTpz": {"profile_id": "", "start_velocity": 0, "max_velocity": 100, "stop_velocity": 0, "acceleration": 1000, "decelertion": 1000},
              "~ callback": {"param": ""},
              "~ delay": {"seconds": 0},
              "~ tryval2": {"x":0,"y":0},
              "~ noparam" : None}

Parameters_Type = dict()

def create_parameter_type_dict():
    for keys in Parameters:
        if keys not in Parameters_Type:
            Parameters_Type[keys] = dict()
        if Parameters[keys] == None:
            Parameters_Type[keys] = None
        else:
            for parameter in Parameters[keys]:
                if isinstance(Parameters[keys][parameter], int):
                    Parameters_Type[keys][parameter] = "int"
                if isinstance(Parameters[keys][parameter], str):
                    Parameters_Type[keys][parameter] = "str"
                if isinstance(Parameters[keys][parameter], float):
                    Parameters_Type[keys][parameter] = "flt"

def type_checker(value_entered, type_correct_value):
        type_messageBox = QMessageBox()
        type_messageBox.setWindowTitle("Invalid type entered")
        type_messageBox.setText("The type of the parameter entered isn't correct. Please change the input and make it the correct type")

        if type_correct_value == "int":
            if not value_entered.isdigit():
                type_messageBox.exec()
                return False
            else:
                return True
        
        elif type_correct_value == "flt":
            if not isfloat(value_entered):
                type_messageBox.exec()
                return False
            else:
                return True

        elif type_correct_value == "str":
            if value_entered.isdigit():
                type_messageBox.exec()
                return False
            elif isfloat(value_entered):
                type_messageBox.exec()
                return False
            else:
                return True


def isfloat(num):
    if num.isdigit():
        return True
    try:
        float(num)
        return True
    except ValueError:
        return False