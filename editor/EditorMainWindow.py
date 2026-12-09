from PySide6.QtCore import Qt
from PySide6.QtWidgets import QDockWidget, QMainWindow, QMessageBox

import vtkmodules.vtkRenderingOpenGL2      # rendering backend
import vtkmodules.vtkInteractionStyle      # interaction styles
from vtkmodules.qt.QVTKRenderWindowInteractor import QVTKRenderWindowInteractor
from vtkmodules.vtkRenderingCore import vtkRenderer, vtkActor, vtkPolyDataMapper
from vtkmodules.vtkFiltersSources import vtkConeSource

from EditorMenu import EditorMenu
from EditorParameterWidget import EditorParameterWidget
from EditorTreeView import EditorTreeView


class EditorMainWindow(QMainWindow) :
    def __init__(self) :
        super().__init__()
        self.editor_menu = EditorMenu(self)
        self.setMenuBar(self.editor_menu)
        self.editor_tree_view = EditorTreeView(self)
        self.editor_tree_dock = QDockWidget("Stage Prims", self)
        self.editor_tree_dock.setObjectName("EditorTreeDock")
        self.editor_tree_dock.setWidget(self.editor_tree_view)
        self.addDockWidget(Qt.LeftDockWidgetArea, self.editor_tree_dock)
        self.editor_parameter_widget = EditorParameterWidget(self)
        self.editor_parameter_dock = QDockWidget("Prim Attributes", self)
        self.editor_parameter_dock.setObjectName("EditorParameterDock")
        self.editor_parameter_dock.setWidget(self.editor_parameter_widget)
        self.addDockWidget(Qt.RightDockWidgetArea, self.editor_parameter_dock)
        self.editor_parameter_widget.attributeEditFailed.connect(
            self._ShowAttributeEditError)

    def _ShowAttributeEditError(self, message):
        QMessageBox.warning(self, "Edit Prim Attribute", message)


    def CreateVtkWidget(self) :
        self.vtk_widget = QVTKRenderWindowInteractor(self)
        self.setCentralWidget(self.vtk_widget)
        self.setWindowTitle("VTK Cone Viewer")
        
        renderer = vtkRenderer()
        render_window = self.vtk_widget.GetRenderWindow()
        render_window.AddRenderer(renderer)
        
        cone = vtkConeSource()
        mapper = vtkPolyDataMapper()
        mapper.SetInputConnection(cone.GetOutputPort())
        actor = vtkActor()
        actor.SetMapper(mapper)
        renderer.AddActor(actor)
        renderer.ResetCamera()

    def Initialize(self) :
        render_window = self.vtk_widget.GetRenderWindow()
        render_window.GetInteractor().Initialize()
        render_window.Render()
