import sys
import Pyside6
from PySide6.QtWidgets import QApplication, QLabel

# Create the application
app = QApplication(sys.argv)

# Create a label widget
label = QLabel("Placeholder")
label.setWindowTitle("Placeholder")
label.resize(300, 100)
label.show()

# Run the event loop
sys.exit(app.exec())
