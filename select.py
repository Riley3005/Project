from PyQt6.QtWidgets import *
from selectUI import *
from update import update_logic
from view import view_logic


class select_logic(QMainWindow, Ui_MainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setupUi(self)

        self.view_dex.clicked.connect(lambda : self.view())
        self.update_dex.clicked.connect(lambda : self.update())

    def update(self) -> None:
        '''creates the update window'''
        self.update_window = update_logic()
        self.update_window.show()

    def view(self) -> None:
        '''creates the viewing window'''
        self.view_window = view_logic()
        self.view_window.show()