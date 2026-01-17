from PySide6.QtCore import QAbstractTableModel, Qt

class SlotModel(QAbstractTableModel):
    def __init__(self, dtc):
        super().__init__()
        self.dtc = dtc

    def rowCount(self, _=None):
        return 1

    def columnCount(self, _=None):
        return 3

    def data(self, index, role):
        if role == Qt.DisplayRole:
            s = self.dtc["slots"]["20"]
            return ["20", s["COMM1"].get("name",""), s["COMM2"].get("name","")][index.column()]
