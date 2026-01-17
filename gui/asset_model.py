from PySide6.QtCore import QAbstractTableModel, Qt

class AssetModel(QAbstractTableModel):
    def __init__(self, carriers):
        super().__init__()
        self.carriers = carriers

    def rowCount(self, _=None):
        return len(self.carriers)

    def columnCount(self, _=None):
        return 2

    def data(self, index, role):
        if role == Qt.DisplayRole:
            c = self.carriers[index.row()]
            return [c["name"], c["radio"]][index.column()]
