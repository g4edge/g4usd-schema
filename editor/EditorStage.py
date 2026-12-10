from pathlib import Path

from pxr import Usd

class EditorStage:
    """Owns the USD stage used by the editor."""

    def __init__(self, stage, source_path=None):
        if stage is None:
            raise ValueError("stage must not be None")

        self.stage = stage
        self.source_path = Path(source_path) if source_path is not None else None

    @classmethod
    def Open(cls, path):
        source_path = Path(path)
        stage = Usd.Stage.Open(str(source_path))
        if stage is None:
            raise RuntimeError(f"Unable to open USD stage: {source_path}")

        return cls(stage, source_path)

    def Reload(self):
        if self.source_path is None:
            raise RuntimeError("Cannot reload a stage without a source path")

        stage = Usd.Stage.Open(str(self.source_path))
        if stage is None:
            raise RuntimeError(f"Unable to reload USD stage: {self.source_path}")

        self.stage = stage
