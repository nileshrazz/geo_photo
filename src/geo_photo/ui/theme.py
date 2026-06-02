from PyQt5.QtWidgets import QApplication


def get_stylesheet(dark: bool) -> str:
	"""Return a stylesheet string for dark or light mode."""
	if dark:
		return """
		/* Dark theme */
		QMainWindow, QWidget, QGroupBox, QTabWidget, QTextEdit {
			background-color: #2b2b2b;
			color: #e6e6e6;
		}
		QTableWidget, QHeaderView, QLineEdit, QSpinBox {
			background-color: #3a3a3a;
			color: #e6e6e6;
			border: 1px solid #444444;
		}
		QPushButton {
			background-color: #4a90e2;
			color: white;
			border-radius: 4px;
			padding: 6px 10px;
		}
		QPushButton:disabled {
			background-color: #6b6b6b;
			color: #cfcfcf;
		}
		QProgressBar {
			background-color: #383838;
			color: #e6e6e6;
			border: 1px solid #444444;
		}
		QHeaderView::section {
			background-color: #333333;
			color: #e6e6e6;
			padding: 4px;
		}
		QCheckBox, QLabel {
			color: #e6e6e6;
		}
		QTabBar::tab:selected { background: #444444; }
		QTabBar::tab:!selected { background: #2f2f2f; }
		"""
	else:
		return """
		/* Light theme (default) */
		QMainWindow, QWidget, QGroupBox, QTabWidget, QTextEdit {
			background-color: #f7f7f7;
			color: #222222;
		}
		QTableWidget, QHeaderView, QLineEdit, QSpinBox {
			background-color: white;
			color: #222222;
			border: 1px solid #d0d0d0;
		}
		QPushButton {
			background-color: #4a90e2;
			color: white;
			border-radius: 4px;
			padding: 6px 10px;
		}
		QPushButton:disabled {
			background-color: #cccccc;
			color: #666666;
		}
		QProgressBar {
			background-color: #e9e9e9;
			color: #222222;
			border: 1px solid #d0d0d0;
		}
		QHeaderView::section {
			background-color: #efefef;
			color: #222222;
			padding: 4px;
		}
		QCheckBox, QLabel {
			color: #222222;
		}
		QTabBar::tab:selected { background: #e6eef8; }
		QTabBar::tab:!selected { background: #f2f2f2; }
		"""


def apply_theme(window, dark: bool):
	"""Apply the selected theme to the given top-level window (and app).

	This sets a stylesheet on the application so all widgets follow the theme.
	"""
	app = QApplication.instance()
	if app is not None:
		app.setStyleSheet(get_stylesheet(dark))
	else:
		# Fallback: set stylesheet on the window only
		window.setStyleSheet(get_stylesheet(dark))

