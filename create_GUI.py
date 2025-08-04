from typing import Sequence
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *
import logging
from EnterParameter import EnterParameterTab
from logger_instance import QTextEditLogger
from initialize_sing_cmd import InitializeTab
from sequence_creator import SequenceCreatorTab
import testfunctions as tf
from initialize_sing_cmd import ics_logger
from parameters import create_parameter_type_dict

logger = logging.getLogger(__name__)

#main window that contains everything
class Window(QMainWindow):
    sig = pyqtSignal()
    def __init__(self):
        super().__init__()

        self.layout = QVBoxLayout()

        create_parameter_type_dict()

        # set parameters for our GUI window
        self.setWindowTitle("GUI")
        self.setStyleSheet("background-color: gainsboro;")
        self.setGeometry(60, 100, 1800, 1100)  # define the dimensions of the GUI --> setGeometry(xcoordinate,ycoordinate,width, height)

        self.tabs = QTabWidget()
        self.tabs.resize(1400, 1100)
        commandstab = QScrollArea(widgetResizable = True)
        commandstab.setWidget(InitializeTab())
        commandstab.setStyleSheet("background-color: ghostwhite;")
        self.tabs.setTabsClosable(True)
        self.tabs.tabCloseRequested.connect(self.handle_tab_close)
        sequencetab = QScrollArea(widgetResizable = True)
        sequencetab.setWidget(SequenceCreatorTab(self.sig))
        sequencetab.setStyleSheet("background-color: ghostwhite")
        self.tabs.addTab(commandstab, "Commands")
        self.tabs.addTab(sequencetab,"Sequence Creator")
        textBox = QTextEdit()
        textBox.setReadOnly(True)
        textBox.setStyleSheet("background-color: white;")

        # prepare logger to display our information
        logTextBox = QTextEditLogger()  # assigns QTextEditLogger class as a child class --> useful to do it this way rather than through a class parameter as we want to assign it to a variable
        logTextBox.sigLog.connect(textBox.append)
        logger.addHandler(logTextBox)  # add handler logTextBox to this logger --> we can then edit it
        logger.setLevel(logging.DEBUG)  # since we added logTextBox to the logger we can now edit it
        tf.logger.addHandler(logTextBox)
        tf.logger.setLevel(logging.DEBUG)
        ics_logger.addHandler(logTextBox)
        ics_logger.setLevel(logging.DEBUG)
        logTextBox.setFormatter(logging.Formatter('%(asctime)s - %(levelname)s - %(message)s'))

        # set widgets to window
        layout = QHBoxLayout()
        widget = QWidget()
        layout.addWidget(self.tabs,3)
        layout.addWidget(textBox,1)
        widget.setLayout(layout)
        self.setCentralWidget(widget)

        # prepare a signal for when a double click occurs on Sequence Creator Tab
        self.sequence_creator = SequenceCreatorTab(self.sig)
        self.sig.connect(self.create_param_tab)
    
    def create_param_tab(self):
        mylist = self.sequence_creator.param_info
        paramtab = QScrollArea(widgetResizable = True)
        paramtab.setWidget(EnterParameterTab(*mylist))
        paramtab.setStyleSheet("background-color: ghostwhite")
        self.tabs.addTab(paramtab,str(mylist[0].text().split('\n')[0][2:]) + ' Parameters')
    
    def handle_tab_close(self, index):
        # Prevent closing the first two tabs (Commands and Sequence Creator)
        if index > 1:
            self.tabs.removeTab(index)