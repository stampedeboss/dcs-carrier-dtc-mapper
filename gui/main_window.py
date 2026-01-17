from PySide6.QtWidgets import QMainWindow, QHBoxLayout, QWidget, QTableView
from gui.asset_model import AssetModel
from gui.slot_model import SlotModel

class MainWindow(QMainWindow):
    def __init__(self, carriers, dtc):
        super().__init__()
        self.setWindowTitle("Carrier DTC Mapper (MVP)")

        left = QTableView()
        left.setModel(AssetModel(carriers))

        right = QTableView()
        right.setModel(SlotModel(dtc))

        layout = QHBoxLayout()
        layout.addWidget(left)
        layout.addWidget(right)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)
