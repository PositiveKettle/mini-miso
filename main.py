import sys
import random
from PySide6 import QtWidgets, QtGui, QtQuick
from PySide6.QtCore import Qt, QTimer, QUrl
from PySide6.QtQuickWidgets import QQuickWidget


window_width = 200
window_height = 200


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
        self.user_debug = QtWidgets.QLabel("", alignment = Qt.AlignCenter)

        # loading image file - dont be TOO big
        img_label = QtWidgets.QLabel()
        pixmap = QtGui.QPixmap("./assets/1.png")

        img_label.setPixmap(pixmap)
        img_label.setScaledContents(True)

        img_label.setMaximumWidth(window_width)
        img_label.setMaximumHeight(window_height)
    

        # creating the QQuick widget
        self.miso_body = QQuickWidget()
        self.miso_body.setClearColor(QtGui.QColor(0, 0, 0, 0))
        self.miso_body.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.miso_body.setSource(QUrl.fromLocalFile("./qml/main.qml"))
        self.miso_body.setResizeMode(QQuickWidget.ResizeMode.SizeRootObjectToView)
        self.miso_body.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)

        #setting up the layout
        self.layout = QtWidgets.QVBoxLayout(self)
        self.layout.addWidget(self.text)
        #self.layout.addWidget(self.user_debug)
        self.layout.addWidget(self.miso_body)
        
        


        # exit condition
        self.close_shortcut = QtGui.QShortcut(QtGui.QKeySequence("Ctrl+2"), self)
        self.close_shortcut.activated.connect(self.close)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self._drag_start_pos = event.position().toPoint()
            self._user_moved = False
            event.accept()
        elif event.button() == Qt.MouseButton.RightButton:
            self.handle_triggered_move()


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
                self.talk(random.choice(self.hello))


    def move_by_user(self, position):
        self._user_moved = True
        self.user_debug.setText(str(self._user_moved))
        self.move(position)


    def handle_triggered_move(self):
        x, y, screen= self.choose_random_point()

        self.move_automatically(x, y, screen)

    def choose_random_point(self):
        screens = QtWidgets.QApplication.screens()
        target_screen = random.choice(screens)


        # define boundaries
        screen_size = target_screen.availableGeometry()

        # calculate bounds
        max_x = max(0, screen_size.width() - widget.width())
        max_y = max(0, screen_size.height() - widget.height())

        rand_x = random.randint(0, max_x)
        rand_y = random.randint(0, max_y)

        return [rand_x, rand_y, target_screen]



    def move_automatically(self, x, y, screen):
        self.talk("I GO to " + str(x) + ", " + str(y))






        





    def talk(self, message):
        self.text.setText(message)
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

