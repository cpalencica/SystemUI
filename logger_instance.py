from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *
import logging

class QTextEditLogger(logging.Handler, QObject):  # logging.Handler acts as a base for other subclasses
    sigLog = pyqtSignal(str)
    def __init__(self):  # self allocates space for the widget, parent finds the parent for a given widget
        logging.Handler.__init__(self)
        QObject.__init__(self)


    def emit(self, logRecord):
        message = str(self.format(logRecord))
        self.sigLog.emit(message)