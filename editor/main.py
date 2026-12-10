import sys

from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QSurfaceFormat

import vtkmodules.qt
vtkmodules.qt.QVTKRWIBase = "QOpenGLWidget"

from EditorMainWindow import EditorMainWindow
from EditorController import EditorController
from EditorModel import EditorModel

# macOS needs a 3.2 core profile; set before creating QApplication                                                     
fmt = QSurfaceFormat()
fmt.setVersion(3, 2)
fmt.setProfile(QSurfaceFormat.CoreProfile)
fmt.setDepthBufferSize(24)
fmt.setSamples(0)
QSurfaceFormat.setDefaultFormat(fmt)

def main() :
    app = QApplication(sys.argv)
    win = EditorMainWindow()
    mod = EditorModel()
    controller = EditorController(mod,win)
    win.resize(800, 600)
    win.CreateVtkWidget()

    win.show()
    win.Initialize()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
