import sys
from PySide6.QtWidgets import QApplication, QFileDialog

from miz.miz_loader import load_mission
from miz.extract_carriers import extract_blue_carriers
from storage.extractor_cache import save_cache
from dtc.dtc_io import load_dtc, clone_dtc
from dtc.carrier_autofill import autofill
from gui.main_window import MainWindow

app = QApplication(sys.argv)

dtc_path, _ = QFileDialog.getOpenFileName(None, "Load DTC", "", "*.dtc")
miz_path, _ = QFileDialog.getOpenFileName(None, "Load MIZ", "", "*.miz")

dtc = clone_dtc(load_dtc(dtc_path))
mission = load_mission(miz_path)
carriers = extract_blue_carriers(mission)
save_cache(miz_path, carriers)

if len(carriers) <= 2:
    autofill(dtc, carriers)

w = MainWindow(carriers, dtc)
w.show()

sys.exit(app.exec())
