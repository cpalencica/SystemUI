# import sample
import logging
import time

logger = logging.getLogger(__name__)


#USE FOR ASYNC STUFF
def callback(param):
    print("ASYNC")
    return 0

#### SECTION: Movement Commands
def AbsoluteMove(x_mm,y_mm):
    logger.info(f'AbsoluteMove called with x_mm: {x_mm}, y_mm: {y_mm}')

def AbsoluteMoveAsync(x_mm,y_mm):
    logger.info(f'AbsoluteMoveAsync called with x_mm: {x_mm}, y_mm: {y_mm}')

def RelativeMove(x_mm ,y_mm):
    logger.info(f'RelativeMove called with x_mm: {x_mm}, y_mm: {y_mm}')

def RelativeMoveAsync(x_mm ,y_mm):
    logger.info(f'RelativeMoveAsync called with x_mm: {x_mm}, y_mm: {y_mm}')

def SetHomingParamAndHome(fast_profile,slow_profile,y_first,y_origin_back,x_origin_back,x_range,y_range,x_offset,y_offset,x_initial,y_initial):
    logger.info(f'SetHomingParamAndHome called with parameters: {fast_profile}, {slow_profile}, {y_first}, {y_origin_back}, {x_origin_back}, {x_range}, {y_range}, {x_offset}, {y_offset}, {x_initial}, {y_initial}')

def Home():
    logger.info('Home called')

def HomeAsync():
    logger.info('HomeAsync called')

def MoveToSensor(sensorid, level, x_mm, y_mm):
    logger.info(f'MoveToSensor called with sensorid: {sensorid}, level: {level}, x_mm: {x_mm}, y_mm: {y_mm}')

# End Section (Movement Commands)


#### Section Set Commands

def SetActiveProfile(profile_id):
    logger.info(f'SetActiveProfile called with profile_id: {profile_id}')

#not sure about this --> what type should the parameters be?
def SetConfig(full_steps_per_rev, motor_max_current, encoder_lines, move_current, hold_current, hold_delay, idle_delay, slip_threshold, belt_pitch_mm, n_pulley_teeth):
    logger.info(f'SetConfig called with parameters: {full_steps_per_rev}, {motor_max_current}, {encoder_lines}, {move_current}, {hold_current}, {hold_delay}, {idle_delay}, {slip_threshold}, {belt_pitch_mm}, {n_pulley_teeth}')
    
# not sure about this one either
def SetDefaultConfig(full_steps_per_rev, motor_max_current, encoder_lines, move_current, hold_current, hold_delay, idle_delay, slip_threshold, belt_pitch_mm, n_pulley_teeth):
    logger.info(f'SetDefaultConfig called with parameters: {full_steps_per_rev}, {motor_max_current}, {encoder_lines}, {move_current}, {hold_current}, {hold_delay}, {idle_delay}, {slip_threshold}, {belt_pitch_mm}, {n_pulley_teeth}')

def SetMotionScaling(n_pulley_teeth,belt_pitch_mm):
    logger.info(f'SetMotionScaling called with parameters: {n_pulley_teeth}, {belt_pitch_mm}')


def SetMoveProfileTpz(profile_id,start_velocity,max_velocity,stop_velocity,acceleration,deceleration):
    logger.info(f'SetMoveProfileTpz called with parameters: {profile_id}, {start_velocity}, {max_velocity}, {stop_velocity}, {acceleration}, {deceleration}')


def SetHomingParam(fast_profile,slow_profile,y_first,y_origin_back,x_origin_back,x_range,y_range,x_offset,y_offset,x_initial,y_initial):
    logger.info(f'SetHomingParam called with parameters: {fast_profile}, {slow_profile}, {y_first}, {y_origin_back}, {x_origin_back}, {x_range}, {y_range}, {x_offset}, {y_offset}, {x_initial}, {y_initial}')

#### SECTION: Get Commands

def GetActiveProfile():
    logger.info(f'GetActiveProfile called')

def GetConfig():
    logger.info(f'GetConfig called')

def GetDefaultConfig():
    logger.info(f'GetDefaultConfig called') 

def GetMotionScaling():
    logger.info(f'GetMotionScaling called')

def GetHomingParameters():
    logger.info(f'GetHomingParameters called')

def GetMoveProfileTpz(name):
    logger.info(f'GetMoveProfileTpz called with name: {name}')
    
def GetPosition():
    logger.info(f'GetPosition called')

def tryval2(x,y):
    logger.info('some x value')
    logger.info('some y value')
    print('tryval2')

def noparam():
    logger.info('no param')
    print('noparam')
    
def delay(seconds):
    time.sleep(int(seconds))
#End Section (Test Functions)