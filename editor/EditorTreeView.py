from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QStandardItem, QStandardItemModel
from PySide6.QtWidgets import QTreeView


class EditorTreeView(QTreeView):
    """Displays the prim hierarchy for the currently loaded editor stage."""

    primSelected = Signal(object)

    def __init__(self, parent=None):
        super().__init__(parent)

        self.prim_model = QStandardItemModel(self)
        self.prim_model.setHorizontalHeaderLabels(["Prim", "Type", "Path"])
        self.setModel(self.prim_model)
        self._editor_stage = None
        self.setUniformRowHeights(True)
        self.setAlternatingRowColors(True)
        self.expandToDepth(0)
        self.selectionModel().currentChanged.connect(self._PrimSelectionChanged)

    def SetEditorStage(self, editor_stage):
        """Replace the displayed hierarchy with the prims from editor_stage."""
        self._editor_stage = editor_stage
        self.prim_model.removeRows(0, self.prim_model.rowCount())

        if editor_stage is None:
            return

        root = editor_stage.stage.GetPseudoRoot()
        for prim in root.GetChildren():
            self._AddPrim(prim, self.prim_model.invisibleRootItem())

        self.expandToDepth(0)
        self.resizeColumnToContents(0)
        self.resizeColumnToContents(1)

    def _AddPrim(self, prim, parent_item):
        row = [
            QStandardItem(prim.GetName()),
            QStandardItem(str(prim.GetTypeName())),
            QStandardItem(str(prim.GetPath())),
        ]
        for item in row:
            item.setEditable(False)
            item.setData(prim.GetPath(), Qt.ItemDataRole.UserRole)

        parent_item.appendRow(row)
        prim_item = row[0]
        for child in prim.GetChildren():
            self._AddPrim(child, prim_item)

    def _PrimSelectionChanged(self, current, previous):
        del previous
        if not current.isValid():
            self.primSelected.emit(None)
            return

        path = current.data(Qt.ItemDataRole.UserRole)
        if path is None:
            self.primSelected.emit(None)
            return

        self.primSelected.emit(self._FindPrim(path))

    def _FindPrim(self, path):
        if self._editor_stage is None:
            return None
        return self._editor_stage.stage.GetPrimAtPath(path)
