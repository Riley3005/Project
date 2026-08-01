from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from updateUI import *
import csv
import os.path
from datetime import *

class update_logic(QMainWindow, Ui_MainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setupUi(self)

        self.plant_date.setDate(QDate.currentDate())
        self.date_harvest.setDate(QDate.currentDate())
        self.water_date.setDate(QDate.currentDate())

        self.next_water_date = datetime.now() + timedelta(days=7)
        

        self.info_enter.clicked.connect(lambda : self.submit())

        

    def submit(self) -> None:
        '''submits user data to data.csv'''
        variety = self.variety.text().strip()
        plant_date = self.plant_date.text()
        plant_amount = self.plant_amount.text().strip()
        water_date = self.water_date.text()
        plant_height = self.plant_height.text().strip()
        date_harvest = self.date_harvest.text()
        amount_harvest = self.amount_harvest.text().strip()
        comment = self.comment.toPlainText()

        if self.watered_check.isChecked():
            water_date = ''
        if self.harvested_check.isChecked():
            date_harvest = ''
        if self.plant_date_check.isChecked():
            plant_date = ''

        if variety == '':
            self.warning.setText("You must have a variety!")

        if variety != '':
            if os.path.isfile('data.csv') == False:
                with open('data.csv', 'w', newline='') as data_csv:
                    csv_content = csv.writer(data_csv)
                    csv_content.writerow(['Variety', 'Plant Date', 'Amount Planted', 'Last Watered', 'Plant Height', 'Date Harvested', 'Amount Harvested', 'Comment(s)'])
                    csv_content.writerow([variety, plant_date, plant_amount, water_date, plant_height, date_harvest, amount_harvest, comment])
                data_csv.close()
            elif os.path.isfile('data.csv') == True:
                with open('data.csv', 'a', newline='') as data_csv:
                    csv_content = csv.writer(data_csv)
                    csv_content.writerow([variety, plant_date, plant_amount, water_date, plant_height, date_harvest, amount_harvest, comment])
            data_csv.close()
            self.reset()

    def reset(self) -> None:
        '''resets user inputs to defaults'''
        self.plant_date.setDate(QDate.currentDate())
        self.date_harvest.setDate(QDate.currentDate())
        self.water_date.setDate(QDate.currentDate())
        self.variety.clear()
        self.plant_amount.clear()
        self.plant_height.clear()
        self.amount_harvest.clear()
        self.comment.clear()
        self.warning.setText(f'Water next: {self.next_water_date.strftime("%A")}')


        self.variety.setFocus()

