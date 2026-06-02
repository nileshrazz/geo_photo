"""Worker thread for long-running operations."""

from PyQt5.QtCore import QThread, pyqtSignal
from typing import Callable, Any


class WorkerThread(QThread):
    """Worker thread to run tasks without blocking UI."""

    finished = pyqtSignal()
    progress = pyqtSignal(int, int)  # current, total
    error = pyqtSignal(str)

    def __init__(self, func: Callable, args: tuple = ()): 
        super().__init__()
        self.func = func
        self.args = args
        self._stop_requested = False

    def stop(self) -> None:
        self._stop_requested = True

    def should_continue(self) -> bool:
        return not self._stop_requested

    def _emit_progress(self, current: int, total: int) -> None:
        self.progress.emit(current, total)

    def run(self):
        """Run the worker function."""
        try:
            self.func(
                *self.args,
                progress_callback=self._emit_progress,
                stop_callback=self.should_continue,
            )
        finally:
            self.finished.emit()
