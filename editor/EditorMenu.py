from PySide6.QtCore import Signal
from PySide6.QtWidgets import QFileDialog, QMenuBar, QMessageBox

from EditorStage import EditorStage


class EditorMenu(QMenuBar):
    """Menu bar for opening USD stages in the editor."""

    stageOpened = Signal(object)

    def __init__(self, parent=None):
        super().__init__(parent)

        self.editor_stage = None

        self.file_menu = self.addMenu("&File")
        self.open_action = self.file_menu.addAction("&Open...")
        self.open_action.triggered.connect(self.OpenStage)

    def OpenStage(self):
        parent = self.parentWidget()
        path, _ = QFileDialog.getOpenFileName(
            parent,
            "Open USD Stage",
            "",
            "USD files (*.usd *.usda *.usdc *.usdz);;All files (*)",
        )
        if path:
            self.LoadStage(path)

    def LoadStage(self, path):
        try:
            self.editor_stage = EditorStage.Open(path)
        except (OSError, RuntimeError) as error:
            QMessageBox.critical(self, "Open USD Stage", str(error))
            return

        self.stageOpened.emit(self.editor_stage)
