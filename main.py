import sys
import random
from PySide6 import QtCore, QtWidgets, QtGui


window_width = 100
window_height = 100


class bodyWidget(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        # setting up the window
        self.setWindowFlags(QtCore.Qt.WindowType.FramelessWindowHint | 
        QtCore.Qt.WindowType.WindowStaysOnTopHint)
        self.setAttribute(QtCore.Qt.WidgetAttribute.WA_TranslucentBackground)


        # basic tests
        self.hello = ["Hello World", "I WILL BE SOUP"]

        self.clickMe = QtWidgets.QPushButton("blank")
        self.text = QtWidgets.QLabel("", alignment = QtCore.Qt.AlignCenter)
        

        # loading image file
        img_label = QtWidgets.QLabel()
        pixmap = QtGui.QPixmap("./assets/1.png")

        img_label.setPixmap(pixmap)
        img_label.setScaledContents(True)

        img_label.setMaximumWidth(window_width)
        img_label.setMaximumHeight(window_height)
    
        self.layout = QtWidgets.QVBoxLayout(self)
        self.layout.addWidget(img_label)
        self.layout.addWidget(self.text)
        self.layout.addWidget(self.clickMe)
        
        self.clickMe.clicked.connect(self.talk)


        # exit condition
        self.close_shortcut = QtGui.QShortcut(QtGui.QKeySequence("Ctrl+2"), self)
        self.close_shortcut.activated.connect(self.close)



    @QtCore.Slot()

    def talk(self):
        self.text.setText(random.choice(self.hello))





if __name__ == "__main__":
        app = QtWidgets.QApplication([])

        widget = bodyWidget()
        widget.resize(window_width, window_height)
        widget.show()


        sys.exit(app.exec())

