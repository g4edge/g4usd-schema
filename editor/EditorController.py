from EditorModel import EditorModel
from EditorMainWindow import EditorMainWindow


class EditorController:
    """Coordinates the editor window and its model."""

    def __init__(self,
                 editor_model: EditorModel,
                 editor_window: EditorMainWindow):
        self.editor_window = editor_window
        self.editor_model = editor_model

        self.editor_window.editor_menu.stageOpened.connect(self.StageOpened)
        self.editor_window.editor_tree_view.primSelected.connect(
            self.editor_window.editor_parameter_widget.SetPrim)

    def StageOpened(self, editor_stage):
        self.editor_model.editor_stage = editor_stage
        self.editor_window.editor_tree_view.SetEditorStage(editor_stage)
        self.editor_window.editor_parameter_widget.SetPrim(None)
