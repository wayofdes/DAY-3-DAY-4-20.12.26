from datetime import datetime
from pathlib import Path
from threading import Lock

from nexus.core.contracts import ILogger, LogLevel


class FileLogger:
    def __init__(self, path: str):
        self.path = Path(path)
        self.lock = Lock()

    def log(self, level: LogLevel, module: str, message: str) -> None:
        with self.lock, self.path.open("a", encoding="utf-8") as out:
            stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(
                f"[{stamp}] [{level.value.strip()}] [{module}] {message}",
                file=out,
                flush=True,
            )


class CompositeLogger:
    def __init__(self):
        self.children: list[ILogger] = []
        self.lock = Lock()

    def add_logger(self, logger: ILogger) -> None:
        with self.lock:
            self.children.append(logger)

    def log(self, level: LogLevel, module: str, message: str) -> None:
        with self.lock:
            targets = self.children.copy()
        for child in targets:
            child.log(level, module, message)
