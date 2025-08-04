from PyQt5.QtWidgets import QApplication
import sys
from create_GUI import Window

"""

P1A / P1B GUI to run specific commands and create sequences

Author: Cristian Palencia (intern)

"""

app = QApplication(sys.argv)
dlg = Window()
dlg.show()
# dlg.raise_()
sys.exit(app.exec_())

# "C:\Users\cpalencia\Videos\Captures\main_GUI.py - Werfen - Coding - Visual Studio Code 2022-08-17 22-49-17.mp4"
