from ast import Param
from inspect import Parameter
from PyQt5.QtWidgets import QListWidget, QAbstractItemView
from PyQt5.QtGui import QDropEvent
from parameters import Parameters

class DropListWidget(QListWidget):
    def __init__(self, parent = None):
        super(DropListWidget, self).__init__(parent)
        self.setAcceptDrops(True)
        self.setDragEnabled(False)
        self.setSelectionMode(QAbstractItemView.MultiSelection)
    
    def dropEvent(self, event):
        super(DropListWidget,self).dropEvent(event)
        for index in range(self.count()+1):
            if self.item(index-1) != None:
                text = self.item(index-1).text().split("\n")[0]
                key = text
                if Parameters[key] != None:
                    for param in Parameters[key]:
                        text += '\n - ' + param + ' : ' + str(Parameters[key][param])
                
                self.item(index-1).setText(text)
            #self.item(index)
