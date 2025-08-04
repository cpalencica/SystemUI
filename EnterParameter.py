from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *
from inspect import getmembers, isroutine, signature
import testfunctions
from parameters import Parameters, Parameters_Type, type_checker

class EnterParameterTab(QWidget):
    def __init__(self, address, func_dict):
        super().__init__()

        #address of double clicked item
        self.address = address
        # dictionary with parameters for function that is double clicked
        self.func_dict = func_dict
        # item = clicked button in list
        
        # tab layout
        self.param_layout = QVBoxLayout()

        self.enter_param_layout = QVBoxLayout()
        self.hbox_layout = QHBoxLayout()
        self.sequence_list = []

        self.functions_list = getmembers(testfunctions, isroutine)


        for i in range(self.enter_param_layout.count()):
            self.enter_param_layout.itemAt(i).widget().deleteLater()

        for i in range(self.hbox_layout.count()):
            self.hbox_layout.itemAt(i).widget().deleteLater()


        # creating widgets for entering parameters
        # for i in range(len(self.functions_list)):
        #     if item.text()[2:] == self.functions_list[i][0]:
        #         sig = signature(self.functions_list[i][1])
        #         self.parameters = sig.parameters
        #         my_func_name = self.functions_list[i][0]

        for key in self.func_dict:
            self.key = QLabel(key,self)
            self.textenter = QLineEdit(self)
            self.textenter.setText(str(Parameters[address.text().split("\n")[0]][key]))
            self.key.setToolTip("hi")
            self.enter_param_layout.addWidget(self.key)
            self.enter_param_layout.addWidget(self.textenter)
            

        # submit / close 
        submit = QPushButton('Submit Parameters',self)
        submit.setStyleSheet("background-color: lightgreen;")
        submit.clicked.connect(lambda: self.clickedsubmit(self.address))
        # closetab = QPushButton('Close Window')
        # closetab.clicked.connect(remTab)

        ## layout stuff
        self.hbox_layout.addWidget(submit)
        # self.hbox_layout.addWidget(closetab)
        
        self.param_layout.addLayout(self.enter_param_layout)
        self.param_layout.addLayout(self.hbox_layout)
        self.param_layout.addStretch()
        self.setLayout(self.param_layout)
    
    def clickedsubmit(self,item):

        for i in range(self.enter_param_layout.count()):
            if i % 2 == 0:
                key1 = item.text().split("\n")[0]
                key2 = self.enter_param_layout.itemAt(i).widget().text()
                val = self.enter_param_layout.itemAt(i+1).widget().text()

                if type_checker(val, Parameters_Type[key1][key2]):
                    Parameters[key1][key2] = val
        
        self.modify_item(item)
    
    def modify_item(self,item):
        text = item.text().split("\n")[0]
        key = text
        if Parameters[key] != None:
            for param in Parameters[key]:
                text += '\n - ' + param + ' : ' + str(Parameters[key][param])
        item.setText(text)
    
    
        
        