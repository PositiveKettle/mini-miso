import sys
import random
from PySide6 import QtWidgets, QtGui
from PySide6.QtCore import Qt, QTimer

window_width = 100
window_height = 100


class bodyWidget(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        # setting up the window
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | 
        Qt.WindowType.WindowStaysOnTopHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)


        # control
        self._user_moved = False


        # basic lines
        self.hello = ["hello. i am soup", "blerg", "blep", "nomf", ":o"]

        self.text = QtWidgets.QLabel("", alignment = Qt.AlignCenter)
        

        # loading image file - dont be TOO big
        img_label = QtWidgets.QLabel()
        pixmap = QtGui.QPixmap("./assets/1.png")

        img_label.setPixmap(pixmap)
        img_label.setScaledContents(True)

        img_label.setMaximumWidth(window_width)
        img_label.setMaximumHeight(window_height)
    

        #setting up the layout
        self.layout = QtWidgets.QVBoxLayout(self)
        self.layout.addWidget(self.text)
        self.layout.addWidget(img_label)

        


        # exit condition
        self.close_shortcut = QtGui.QShortcut(QtGui.QKeySequence("Ctrl+2"), self)
        self.close_shortcut.activated.connect(self.close)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self._drag_start_pos = event.position().toPoint()
            self._user_moved = False
            event.accept()


    def mouseMoveEvent(self, event):
        if event.buttons() & Qt.MouseButton.LeftButton:
            current_pos = event.position().toPoint()
            new_pos = self.pos() + (event.position().toPoint() - self._drag_start_pos)
            distance = (current_pos - new_pos).manhattanLength()

            if distance >= QtWidgets.QApplication.startDragDistance():
                self.move_by_user(new_pos)

            event.accept()

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.LeftButton:
            if self._user_moved:
                self._user_moved = False
            else:
                self.talk("")

    def move_by_user(self, position):
        self._user_moved = True
        self.move(position)

    def move_automatically(self):
        pass

    def talk(self, message):
        self.text.setText(random.choice(self.hello))
        QTimer.singleShot(1000, self.text.clear)





if __name__ == "__main__":
        app = QtWidgets.QApplication([])

        widget = bodyWidget()
        widget.resize(window_width, window_height)

        # get usable screen bounds
        screen_size = app.primaryScreen().availableGeometry()

        # calculate bounds
        max_x = max(0, screen_size.width() - widget.width())
        max_y = max(0, screen_size.height() - widget.height())

        starting_x = screen_size.left() + random.randint(0, max_x)
        starting_y = screen_size.top() + random.randint(0, max_y)

        # initialize
        widget.move(starting_x, starting_y)
        widget.show()


        sys.exit(app.exec())

