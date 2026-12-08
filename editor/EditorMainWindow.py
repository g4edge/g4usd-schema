from PySide6.QtWidgets import QMainWindow

import vtkmodules.vtkRenderingOpenGL2      # rendering backend
import vtkmodules.vtkInteractionStyle      # interaction styles
from vtkmodules.qt.QVTKRenderWindowInteractor import QVTKRenderWindowInteractor
from vtkmodules.vtkRenderingCore import vtkRenderer, vtkActor, vtkPolyDataMapper
from vtkmodules.vtkFiltersSources import vtkConeSource


class EditorMainWindow(QMainWindow) :
    def __init__(self) :
        super().__init__()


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
