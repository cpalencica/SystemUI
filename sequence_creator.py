from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *
from inspect import getmembers, isroutine, signature
import testfunctions
import threading
from listwidget import DropListWidget
import time

class SequenceCreatorTab(QWidget): 
    param_info = []
    def __init__(self, signal):
        super().__init__()

        self.signal = signal
        ##### SECOND WINDOW
        self.enter_param_layout = QVBoxLayout()
        self.hbox_layout = QHBoxLayout()
        

        self.cmd_select = QListWidget()
        self.cmd_select.setAcceptDrops(False)
        self.cmd_select.setDragEnabled(True)
        self.drops = DropListWidget()

        self.functions_list = getmembers(testfunctions, isroutine)

        #list with tuples ('func_name', func location in memory), ...
        for i in range(len(self.functions_list)):
            item = QListWidgetItem('~ ' + self.functions_list[i][0])
            self.cmd_select.addItem(item)

        self.all_commands = []
        for x in range(self.cmd_select.count()):
            self.all_commands.append(self.cmd_select.item(x).text()[2:])


        #items will consist a list of ListWidgetItems.

        self.drops.itemDoubleClicked.connect(self.onClicked)
                    
        self.sequence_layout = QHBoxLayout()

        cmd_layout = QVBoxLayout()
        drop_layout = QVBoxLayout()
        c_r_layout = QHBoxLayout()

        self.file_path = None

        self.open_new_file_shortcut = QShortcut(QKeySequence('Ctrl+O'), self)
        self.open_new_file_shortcut.activated.connect(self.open_new_file)

        self.save_current_file_shortcut = QShortcut(QKeySequence('Ctrl+S'), self)
        self.save_current_file_shortcut.activated.connect(self.save_current_file)

        self.delete_item = QShortcut(QKeySequence('BackSpace'), self)
        self.delete_item.activated.connect(self.removeSel)

        self.run_section = QShortcut(QKeySequence('Shift+R'), self)
        self.run_section.activated.connect(self.run_portion_thread)

        self.cmd_lbl = QLabel('Commands',self)
        self.title = QLabel('Untitled File')
        # create = QPushButton('Save Sequence')
        # create.clicked.connect(self.save_current_file)
        # open = QPushButton('Open a Sequence')
        # open.clicked.connect(self.open_new_file)
        # delete = QPushButton('Remove Command')
        # delete.clicked.connect(self.removeSel)
        run = QPushButton('RUN')
        run.setIcon(self.style().standardIcon(getattr(QStyle, 'SP_MediaPlay')))
        run.setFont(QFont('Times font', 9))
        run.setStyleSheet("background-color: lightgreen")
        run.clicked.connect(self.thread_function)

        rep_layout = QHBoxLayout()
        self.reps = QLineEdit('1')
        rep_lbl = QLabel('Repetitions: ')
        rep_layout.addWidget(rep_lbl)
        rep_layout.addWidget(self.reps)

        cmd_layout.addWidget(self.cmd_lbl)
        cmd_layout.addWidget(self.cmd_select)

        #portion below qlistwidget --> delete cmd, edit param, save, run
        # c_r_layout.addWidget(delete)
        # c_r_layout.addWidget(create)
        # c_r_layout.addWidget(open)
        c_r_layout.addWidget(run)

        drop_layout.addWidget(self.title)
        drop_layout.addLayout(c_r_layout)
        drop_layout.addWidget(self.drops)
        drop_layout.addLayout(rep_layout)

        self.sequence_layout.addLayout(cmd_layout)
        self.sequence_layout.addLayout(drop_layout)
        self.setLayout(self.sequence_layout)


    def open_new_file(self):


        self.file_path, filter_type = QFileDialog.getOpenFileName(self, "Open new file","", "All files (*)")

        if self.file_path:
            self.drops.clear()
            self.title.setText(QFileInfo(self.file_path).fileName())
            with open(self.file_path, "r") as f:
                lines = f.readlines()
                items = ""

                for line in lines:
                    items = items + line

                values = items.split('~ ')
                values.pop(0)
                
                for i in range(len(values)):
                    values[i] = values[i].strip()
                    
                for cmd in self.all_commands:
                    for i in range(len(values)):
                        if cmd in values[i]:
                            values[i] = '~ ' + values[i]

                for val in values:
                    QListWidgetItem(val, self.drops)
        else:
            self.invalid_path_alert_message()


    def save_current_file(self):

        if not self.file_path:
            new_file_path, filter_type = QFileDialog.getSaveFileName(self, "Save this file as...", "", "All files (*)")
            if new_file_path:
                self.file_path = new_file_path
            else:
                self.invalid_path_alert_message()
                return False

        with open(self.file_path + '.txt', 'w') as f:
            for i in range(self.drops.count()):
                f.write(self.drops.item(i).text() + '\n')


    def closeEvent(self, event):
        messageBox = QMessageBox()
        title = "Quit Application?"
        message = "WARNING !!\n\nIf you quit without saving, any changes made to the file will be lost.\n\nSave file before quitting?"
       
        reply = messageBox.question(self, title, message, messageBox.Yes | messageBox.No |
                messageBox.Cancel, messageBox.Cancel)
        if reply == messageBox.Yes:
            return_value = self.save_current_file()
            if return_value == False:
                event.ignore()
        elif reply == messageBox.No:
            event.accept()
        else:
            event.ignore()

    def invalid_path_alert_message(self):
        messageBox = QMessageBox()
        messageBox.setWindowTitle("Invalid file")
        messageBox.setText("Selected filename or path is not valid. Please select a valid file.")
        messageBox.exec()


    def removeSel(self):
        listItems=self.drops.selectedItems()
        if not listItems: return        
        for item in listItems:
            self.drops.takeItem(self.drops.row(item))

    def run_sequence(self):
        print('LOOK HERE')
        for i in range(int(self.reps.text())):
            for i in range(self.drops.count()):
                if '\n' in self.drops.item(i).text():
                    line = self.drops.item(i).text()
                    func_name = line[2:self.drops.item(i).text().find('\n')]
                    res = [i for i in range(len(line)) if line.startswith(':',i)]
                    param_val = line.split(' - ')
                    param_val.pop(0)
                    for i in range(len(param_val)):
                        param_val[i] = param_val[i].strip().split(':')[1]

                else: 
                    param_val = []
                    func_name = self.drops.item(i).text()[2:]

                myfunc = getattr(testfunctions, func_name)
                myfunc(*param_val)

                time.sleep(.005)


        
    def thread_function(self):
        self.run_thread = threading.Thread(target=self.run_sequence)
        self.run_thread.start()

        return

    #### function for running a portion of a sequence
    def run_portion(self):

        listItems=self.drops.selectedItems()
        for i in range(len(listItems)):
           listItems[i] = listItems[i].text()

        if not listItems: return 

        for i in range(int(self.reps.text())):
            for i in range(len(listItems)):
                if '\n' in listItems[i]:
                    line = listItems[i]
                    func_name = line[2:listItems[i].find('\n')]
                    param_val = line.split(' - ')
                    param_val.pop(0)
                    for i in range(len(param_val)):
                        param_val[i] = param_val[i].strip().split(':')[1]

                else: 
                    param_val = []
                    func_name = listItems[i][2:]

                myfunc = getattr(testfunctions, func_name)
                myfunc(*param_val)

                time.sleep(.005)



    def run_portion_thread(self):
        self.run_p_thread = threading.Thread(target=self.run_portion)
        self.run_p_thread.start()
        
        
    def onClicked(self,item):
        # add necessary information to create layout into queue --> attr
        # everything in queue will be passed onto a thread in create_GUI into EnterParameter to create the parameter tab
        # if the queue ever has information, whatever is on the queue will be passed onto the EnterParameter thread
        # when it is it will create the layout, and add the tab. This is important as it will only create the tab when queue
        # has information which will only happen when a double click happens
    
        while len(self.param_info) > 0:
            self.param_info.pop()
                #necessary to pass the address of the item
        self.param_info.append(item)

        for i in range(len(self.functions_list)):
            if item.text().split("\n")[0][2:] == self.functions_list[i][0]:
                sig = signature(self.functions_list[i][1])
                self.parameters = sig.parameters
                my_func_name = self.functions_list[i][0]

        # dictionary with parameters
        self.param_info.append(self.parameters)
        
        if len(self.parameters.keys()) > 0:
            self.signal.emit()
        
    
class Worker(QThread):
    def __init__(self, func, args):
        super(Worker, self).__init__()
        self.func = func
        self.args = args