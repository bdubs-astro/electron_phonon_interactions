'''
Tabbed Plot Window — class for creating a Qt-backed matplotlib tabbed window.

Usage:
    from add_plot_tab import TabbedPlotWindow
    win = TabbedPlotWindow('My App')
    win.show()
    fig = win.add_tab('Plot 1')
    ax = fig.add_subplot(111)
    ax.plot(...)
    fig.canvas.draw()
    win.exec()
'''
import sys

import matplotlib
matplotlib.use('QtAgg')
from matplotlib.figure import Figure
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.backends.backend_qt import NavigationToolbar2QT as NavigationToolbar
from matplotlib.backends.qt_compat import QtGui, QtWidgets  # type: ignore[attr-defined]


class TabbedPlotWindow:
    def __init__(self, title='Tabbed Plot Window'):
        self.app = QtWidgets.QApplication.instance() or QtWidgets.QApplication(sys.argv)
        self.window = QtWidgets.QMainWindow()
        self.tabs = QtWidgets.QTabWidget()
        self.window.setCentralWidget(self.tabs)
        self.window.setWindowTitle(title)
        self.log_widget = None

    def add_tab(self, title, figsize=(7, 5)):
        """Add a new tab with a matplotlib figure; return the Figure."""
        fig = Figure(figsize=figsize)
        canvas = FigureCanvas(fig)
        toolbar = NavigationToolbar(canvas, self.tabs)
        widget = QtWidgets.QWidget()
        layout = QtWidgets.QVBoxLayout(widget)
        layout.addWidget(toolbar)
        layout.addWidget(canvas)
        self.tabs.addTab(widget, title)
        self.tabs.setCurrentIndex(self.tabs.count() - 1)
        self.app.processEvents()
        return fig

    def add_log_tab(self, title='Log'):
        """Add a tab containing a read-only, monospaced text log; return the QPlainTextEdit widget."""
        text_edit = QtWidgets.QPlainTextEdit()
        text_edit.setReadOnly(True)
        text_edit.setLineWrapMode(QtWidgets.QPlainTextEdit.LineWrapMode.NoWrap)
        text_edit.setFont(QtGui.QFont('Consolas', 10))
        self.tabs.addTab(text_edit, title)
        self.log_widget = text_edit
        return text_edit

    def log(self, message):
        """Append a status message to the log tab, creating it if it doesn't exist yet."""
        text_edit = self.log_widget or self.add_log_tab()
        text_edit.appendPlainText(message)
        self.app.processEvents()

    def show(self, width=820, height=620):
        """Show the window at normal size."""
        self.window.show()
        self.app.processEvents()
        self.window.showNormal()
        self.window.resize(width, height)
        self.app.processEvents()

    def raise_to_front(self):
        """Bring the window to the foreground."""
        self.window.raise_()
        self.window.activateWindow()

    def exec(self):
        """Start the Qt event loop. Blocks until the window is closed."""
        sys.exit(self.app.exec())


if __name__ == "__main__":
    win = TabbedPlotWindow('Tabbed Plot Window Example')
    win.show()

    fig1 = win.add_tab('Example Plot 1')
    ax1 = fig1.add_subplot(111)
    ax1.plot([0, 1, 2], [0, 1, 0])
    ax1.set_title('Example Plot 1')
    fig1.canvas.draw()

    fig2 = win.add_tab('Example Plot 2')
    ax2 = fig2.add_subplot(111)
    ax2.plot([0, 1, 2], [1, 0, 1])
    ax2.set_title('Example Plot 2')
    fig2.canvas.draw()

    win.raise_to_front()
    win.exec()