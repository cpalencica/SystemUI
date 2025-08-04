from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *
import logging
from inspect import getmembers, isroutine, signature
import testfunctions
from testfunctions import *
from parameters import Parameters, Parameters_Type, type_checker
# import sample
import threading

ics_logger = logging.getLogger(__name__)

class InitializeTab(QWidget): 
    def __init__(self):
        super().__init__()
        self.sample_check = 0
        self.h_init_check = 0

        '''
        L3 = sample.instrument.L3("L3")

        # Get the firmware version
        version = sample.Version()
        L3.GetFirmwareVersion(version)

        # Get the commit info
        commit_info = sample.HWInfo()
        L3.GetCommitInfo(commit_info)

        status = sample.CommandStatus()
        status.status = sample.CommandStatus.CommandStatusEnum.kFail

        # configure the board to have a fluid transfer subsystem
        L3.Configure(sample.instrument.kSampleFTS, status)

        version_info = 'L3 Version is: ' + str(version.major_version_) + ' ' + str(version.minor_version_) + ' ' + str(
            version.patch_version_) + ' ' + str(version.build_number_)

        version_reporter = sample.instrument.submodule.L4VersionReporter("L3.SampleFTS.L4VersionReporter")
        l4_version_report = sample.String()

        if version_reporter.CheckAllL4Versions(l4_version_report) == sample.CommandStatus.CommandStatusEnum.kFail:
            logging.info(l4_version_report.val)
        else:
            print(l4_version_report.val)
            L4_version=f"All L4 Boards Running Version {l4_version_report.val}"
        '''

        
        ##### FIRST WINDOW
        # initialize section
        self.version_layout = QHBoxLayout()
        self.L3Version = QPushButton('Get L3 Version', self)
        self.L3Version.setStyleSheet("background-color: orange")
        self.L3Version.clicked.connect(lambda: self.getL3Version())
        self.L4Version = QPushButton('Get L4 Version', self)
        self.L4Version.setStyleSheet("background-color: orange")
        self.L4Version.clicked.connect(lambda: self.getL4Version())
        self.config_sample = QPushButton('Configure Sample', self)
        self.config_sample.clicked.connect(lambda: self.config_sample_func())
        self.config_sample.setStyleSheet("background-color: palegoldenrod")
        self.version_layout.addWidget(self.L3Version)
        self.version_layout.addWidget(self.L4Version)
        self.init_layout = QVBoxLayout()
        self.init_hbot = QPushButton('Initialize HBot', self)
        self.init_hbot.setStyleSheet("background-color: palegoldenrod")
        self.init_hbot.clicked.connect(self.init_hbot_func)


        ##### Command Sections
        # layouts that will be used whenever we press 'Get Parameters' button (self.getparam)
        self.grid = QGridLayout()
        self.last = QVBoxLayout()
        self.memory_dict = {}
        self.submit_init_layout = QHBoxLayout()
        
        # creating a list that will go into our combobox --> dropdown menu
        self.functions_list = getmembers(testfunctions, isroutine)
        self.list = []
        self.list.append('---')
        for i in range(len(self.functions_list)):
            self.list.append(self.functions_list[i][0])
        
        # creating out combo box
        self.combo = QComboBox()
        self.combo.addItems(self.list)
        self.combo.activated[str].connect(self.command_selected)
        self.combo.setDisabled(True)
        self.combo.setStyleSheet("background-color: white;")

        # setting up our layout that includes our dropdown menu (self.combo), 
        get_info_layout = QHBoxLayout()
        get_info_layout.addWidget(self.combo)
        self.getparam = QPushButton('GO', self)
        self.getparam.clicked.connect(self.find_get_parameters)
        self.getparam.setStyleSheet("background-color: lightgreen")
        self.getparam.setDisabled(True)
        self.param_label = QLabel('Parameters: ', self)
        get_info_layout.addWidget(self.getparam)
        self.bottomLabel = QLabel('', self)
        

        ##### Create FIRST WINDOW
        self.command_layout = QVBoxLayout()
        self.command_layout.addLayout(self.version_layout)
        self.command_layout.addWidget(self.config_sample)
        self.init_layout.addWidget(self.init_hbot)
        self.command_layout.addLayout(self.init_layout)
        self.command_layout.addWidget(self.param_label)
        self.command_layout.addLayout(get_info_layout)
        self.command_layout.addWidget(self.bottomLabel)
        self.command_layout.addStretch()   
        self.setLayout(self.command_layout) 
        

    # function that gets L3 version
    def getL3Version(self):
        ics_logger.info('L3 Version')

    # function that gets L4 version
    def getL4Version(self):
        ics_logger.info('L4 Version') 

    def config_sample_func(self):
        #more sample stuff

        '''
        L3 = sample.instrument.L3("l3")
        L3.Configure(sample.instrument.kSampleFTS, status)
        '''

        ics_logger.info("configured sample")
        
        self.sample_check = 1

        if self.sample_check == 1 and self.h_init_check == 1:
            self.combo.setDisabled(False)
            self.getparam.setDisabled(False)

    
    def init_hbot_func(self):
        ics_logger.info("On HBot Initialization, would you like to home or not (y/n)?")
        
        for i in range(self.submit_init_layout.count()):
            self.submit_init_layout.itemAt(i).widget().deleteLater()

        def get_init_input():
            val = self.h_init_enter.text()

            self.h_init_check = 1
            
            if 'y' in val or 'Y' in val:
                'sg.Initialize(True)'
                ics_logger.info("Initializing HBot and Homing")
            
            elif 'n' in val or 'N' in val:
                'sg.Initialize(False)'
                ics_logger.info("Initializing HBot without Homing") 

            if self.sample_check == 1 and self.h_init_check == 1:
                self.combo.setDisabled(False)
                self.getparam.setDisabled(False)
           

            for i in range(self.submit_init_layout.count()):
                self.submit_init_layout.itemAt(i).widget().deleteLater()
 
             
        self.h_init_enter = QLineEdit()
        self.h_init_enter.setStyleSheet("background-color: white;")
        self.submit_init_layout.addWidget(self.h_init_enter)
        self.submit_init = QPushButton('Submit')
        self.submit_init.setStyleSheet("background-color: lightgreen;")
        self.submit_init_layout.addWidget(self.submit_init)
        self.submit_init.clicked.connect(get_init_input)
        self.init_layout.addLayout(self.submit_init_layout)

    
    def command_selected(self, text):
        self.command_text = text
    

    # function that that is connected to 'Get Parameters' button (self.getparam) --> looks at our function selected on dropdown,
    # get the parameters for that function, and creates the necessary widgets so that the user can enter the parameters
    def find_get_parameters(self):                
        # method to delete widgets in case user presses 'Get Parameters' (self.getparam) several times
        for i in range(self.grid.count()):
            self.grid.itemAt(i).widget().deleteLater()

        for i in range(self.last.count()):
            self.last.itemAt(i).widget().deleteLater()

        
        functions_list = getmembers(testfunctions,isroutine)
        function_dict = {}
        for i in range (len(functions_list)):
            function_dict[functions_list[i][0]] = getattr(testfunctions,functions_list[i][0])

        
        # finding the content of current item in combo box
        content = self.combo.currentText()
        
        # showing content on the screen though label
        if content == '---':
            pass
        else:
            self.bottomLabel.setText("You have selected " + content)

        # create a dictionary with the parameters
        for key in function_dict:
            if content == '---':
                pass
            elif key == content:
                sig = signature(function_dict[key])
                self.parameters = sig.parameters
                my_func_name = key

        # as long as the user isnt on the '---' option --> run for loop to continue creating necessary widgets to enter parameters
        if content == '---':
            pass  
        else:      
            for key in self.parameters:
                self.key = QLabel(key,self)
                self.textenter = QLineEdit(self)
                self.textenter.setText(str(Parameters["~ " + self.command_text][key]))
                self.grid.addWidget(self.key)
                self.grid.addWidget(self.textenter)
        

        self.add_bottom_buttons(my_func_name)


    def run_gui_func(self, func_name, param_list):
        myfunc = getattr(testfunctions, func_name)
        myfunc(*param_list)
    
    def run_gui_func_thread(self, func_name, param_list):
        mythread = threading.Thread(target= lambda: self.run_gui_func(func_name,param_list))
        mythread.start()

        return
    
    # when the user clicks the 'Enter Parameters' button (self.submit) we want to check if they
        # entered all the necessary parameters
        # and if they did we want to save all the values in there
    def clicked_param(self, my_func_name):
        print(self.grid.count())
        if Parameters["~ " + my_func_name] == None:
            pass
        else:
            print(my_func_name, "going to for loop")
            for i in range(self.grid.count()):
                if i % 2 == 0:
                    key1 = "~ " + self.command_text
                    key2 = self.grid.itemAt(i).widget().text()
                    val = self.grid.itemAt(i+1).widget().text()
                    if type_checker(val, Parameters_Type[key1][key2]):
                        Parameters[key1][key2] = val
                        ics_logger.info(f'You entered {Parameters[key1][key2]} for {key2}')



        if Parameters["~ " + self.command_text] != None:
            parameters = [Parameters["~ " + self.command_text][elem] for elem in Parameters["~ " + self.command_text].keys()]
        else:
            parameters = []

        if len(parameters) == len(self.parameters) and len(self.parameters) > 0:
            '''
            for (key,i) in zip(sig.parameters,parameters):
                ics_logger.info(f'You entered {Parameters["~ " + self.command_text][i]} for {key}')
            '''
            self.run_func.clicked.connect(lambda: self.run_gui_func_thread(my_func_name, parameters))
            self.last.addWidget(self.run_func)

        elif len(self.parameters) == 0:
            ics_logger.info("There are no parameters to enter for this command. Please select \'Run\' to commence your command.")

            self.run_func.clicked.connect(lambda: self.run_gui_func_thread(my_func_name, parameters))
            self.last.addWidget(self.run_func)

    def add_bottom_buttons(self, my_func_name):
        self.submit = QPushButton('Enter Parameters',self)
        self.submit.setStyleSheet("background-color: lightgreen")
        self.run_func = QPushButton('RUN',self)
        self.run_func.setIcon(self.style().standardIcon(getattr(QStyle, 'SP_MediaPlay')))
        self.run_func.setFont(QFont('Times font', 9))
        self.run_func.setStyleSheet("background-color: lightgreen")
        self.command_layout.addLayout(self.grid)
        self.command_layout.addLayout(self.last)
        self.command_layout.addStretch(1)

        if Parameters["~ " + my_func_name] == None:
            print("no params")
            self.clicked_param(my_func_name)
        else:
            print("params occurred")
            #creating our widget to enter parameters and to run our function (self.submit and self.run_func, respectively)
            self.submit.clicked.connect(lambda: self.clicked_param(my_func_name))    
            self.last.addWidget(self.submit)
        