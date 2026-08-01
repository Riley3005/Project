#from update import *
from select import *

def main():
    application = QApplication([])
    window = select_logic()
    window.show()
    application.exec()


if __name__ == "__main__":
    main()