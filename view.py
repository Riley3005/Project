from PyQt6.QtWidgets import *
from viewUI import *
import csv


class view_logic(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        try:
            self.data_load()

        except FileNotFoundError:
            print("there is no data to load")
            return

        self.historical_view.setColumnCount(8)
        self.historical_view.setHorizontalHeaderLabels(['Variety', 'Plant Date', 'Amount Planted', 'Last Watered', 'Plant Height', 'Harvest Date', 'Amount Harvested', 'Comment'])

        self.variety_select.currentTextChanged.connect(self.load_table)
        self.variety_select.currentTextChanged.connect(self.load_label)

    def data_load(self):
        '''loads data into drop down'''
        self.variety_list = []
                
        with open("data.csv", "r", newline='') as data_csv:
            reader = csv.reader(data_csv)
            data = list(reader)

            for row in data: # change iterator
                if row[0] not in self.variety_list: #change iterator
                    self.variety_list.append(row[0]) #change iterator
            self.variety_list.remove("Variety")
            self.variety_select.addItems(self.variety_list)
  
    def load_table(self, selected_plant): #type hint
        '''load selected plant information into table'''
        selected_plant_rows = []

        with open("data.csv", "r", newline='') as data_csv:
            reader = csv.reader(data_csv)
            data = list(reader)

        self.historical_view.clearContents()
        self.historical_view.setRowCount(0)

        for row in data:
            if row[0] == selected_plant:
                selected_plant_rows.append(row)

        self.historical_view.setRowCount(len(selected_plant_rows))

        variety_name = QTableWidgetItem(selected_plant_rows[0][0])
        self.historical_view.setItem(0,0,variety_name)

        for row, (vareity, plant_date, plant_amount, water_date, plant_height, harvest_date, harvest_amount, comment) in enumerate(selected_plant_rows):
            column_variety = QTableWidgetItem(vareity)
            column_plant_date = QTableWidgetItem(plant_date)
            column_plant_amount = QTableWidgetItem(plant_amount)
            column_water_date = QTableWidgetItem(water_date)
            column_plant_height = QTableWidgetItem(plant_height)
            column_harvest_date = QTableWidgetItem(harvest_date)
            column_harvest_amount = QTableWidgetItem(harvest_amount)
            column_comment = QTableWidgetItem(comment)
            self.historical_view.setItem(row,0,column_variety)
            self.historical_view.setItem(row,1,column_plant_date)
            self.historical_view.setItem(row,2,column_plant_amount)
            self.historical_view.setItem(row,3,column_water_date)
            self.historical_view.setItem(row,4,column_plant_height)
            self.historical_view.setItem(row,5,column_harvest_date)
            self.historical_view.setItem(row,6,column_harvest_amount)
            self.historical_view.setItem(row,7,column_comment)

    def load_label(self, selected_plant):
        '''load selected plant information into labels'''
        label_list = ['','','','','','','','']
        selected_plant_rows = []

        with open("data.csv", "r", newline='') as data_csv:
            reader = csv.reader(data_csv)
            data = list(reader)

        for row in data:
            if row[0] == selected_plant:
                selected_plant_rows.append(row)

        for i in range(len(selected_plant_rows)):
            index = (len(selected_plant_rows)-1) - i
            for item in range(len(selected_plant_rows[index])):
                if all(label_list) == True:
                    break
                if label_list[item] != '':
                    label_list[item] = label_list[item]
                elif label_list[item] == '':
                    label_list[item] = selected_plant_rows[index][item]


    
        self.plant_date_display.setText(label_list[1])
        self.plant_amount_display.setText(label_list[2])
        self.water_date_display.setText(label_list[3])
        self.plant_height_display.setText(label_list[4])
        self.date_harvest_display.setText(label_list[5])
        self.harvest_amount_display.setText(label_list[6])
        self.comment_display.setText(label_list[7])


        #print(label_list)
 

