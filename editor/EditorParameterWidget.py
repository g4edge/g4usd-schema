import ast

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QAbstractItemView,
    QTableWidget,
    QTableWidgetItem,
)


class EditorParameterWidget(QTableWidget):
    """Displays and edits the attributes on the selected USD prim."""

    attributeEditFailed = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)

        self._prim = None
        self._attribute_names = []
        self._display_values = {}

        self.setColumnCount(3)
        self.setHorizontalHeaderLabels(["Attribute", "Type", "Value"])
        self.setAlternatingRowColors(True)
        self.setEditTriggers(QAbstractItemView.EditTrigger.DoubleClicked |
                             QAbstractItemView.EditTrigger.EditKeyPressed |
                             QAbstractItemView.EditTrigger.AnyKeyPressed)
        self.itemChanged.connect(self._HandleItemChanged)

    def SetPrim(self, prim):
        """Display the attributes of prim, or clear the table for None."""
        self._prim = prim
        self._attribute_names = []
        self._display_values = {}

        self.blockSignals(True)
        try:
            self.setRowCount(0)
            if prim is None:
                return

            attributes = sorted(prim.GetAttributes(),
                                key=lambda attribute: str(attribute.GetName()))
            self.setRowCount(len(attributes))
            for row, attribute in enumerate(attributes):
                name = str(attribute.GetName())
                type_name = str(attribute.GetTypeName())
                value = attribute.Get()
                display_value = "" if value is None else str(value)

                self._attribute_names.append(name)
                self._display_values[name] = display_value
                self.setItem(row, 0, self._ReadOnlyItem(name))
                self.setItem(row, 1, self._ReadOnlyItem(type_name))
                self.setItem(row, 2, QTableWidgetItem(display_value))
        finally:
            self.blockSignals(False)

        self.resizeColumnsToContents()

    def _ReadOnlyItem(self, text):
        item = QTableWidgetItem(text)
        item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
        return item

    def _HandleItemChanged(self, item):
        if item.column() != 2 or self._prim is None:
            return

        row = item.row()
        if row < 0 or row >= len(self._attribute_names):
            return

        name = self._attribute_names[row]
        attribute = self._prim.GetAttribute(name)
        previous_value = self._display_values[name]
        try:
            value = self._ParseValue(item.text(), str(attribute.GetTypeName()))
            if not attribute.Set(value):
                raise ValueError(f"Unable to set attribute '{name}'")
        except (TypeError, ValueError, SyntaxError) as error:
            self.blockSignals(True)
            item.setText(previous_value)
            self.blockSignals(False)
            self.attributeEditFailed.emit(
                f"Unable to edit attribute '{name}': {error}")
            return

        self._display_values[name] = item.text()

    @staticmethod
    def _ParseValue(text, type_name):
        scalar_type = type_name.removesuffix("[]")
        is_array = type_name.endswith("[]")

        if is_array:
            value = ast.literal_eval(text)
            if not isinstance(value, (list, tuple)):
                raise ValueError("array values must use a list or tuple")
            return list(value)

        if scalar_type == "bool":
            lowered = text.strip().lower()
            if lowered not in ("true", "false"):
                raise ValueError("boolean values must be true or false")
            return lowered == "true"

        if scalar_type in ("int", "int64", "uint", "uint64"):
            return int(text.strip())

        if scalar_type in ("half", "float", "double"):
            return float(text.strip())

        if scalar_type in ("string", "token", "asset"):
            try:
                value = ast.literal_eval(text)
            except (SyntaxError, ValueError):
                value = text
            if not isinstance(value, str):
                raise ValueError("text values must be strings")
            return value

        try:
            return ast.literal_eval(text)
        except (SyntaxError, ValueError):
            return text
