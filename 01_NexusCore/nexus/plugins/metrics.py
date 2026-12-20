from threading import Lock

from nexus.core.contracts import IEventBus, ILogger, LogLevel
from nexus.core.models import DomainEvent


class MetricsCollectorPlugin:
    name = "MetricsCollectorPlugin"

    def __init__(self) -> None:
        self.lock = Lock()
        self.devices = self.packets = 0
        self.low: float | None = None
        self.high: float | None = None
        self.logger: ILogger | None = None

    def initialize(self, bus: IEventBus, logger: ILogger) -> None:
        self.logger = logger
        bus.subscribe("device.registered", self.register)
        bus.subscribe("telemetry.updated", self.update)

    def register(self, event: DomainEvent) -> None:
        with self.lock:
            if self.logger is not None:
                self.devices += 1

    def update(self, event: DomainEvent) -> None:
        temp = float(event.payload.rsplit(":", 1)[1])
        with self.lock:
            if self.logger is None:
                return
            self.packets += 1
            self.low = temp if self.low is None else min(temp, self.low)
            self.high = temp if self.high is None else max(temp, self.high)

    def shutdown(self) -> None:
        with self.lock:
            logger, self.logger = self.logger, None
            temps = (
                f"min {self.low} °C, max {self.high} °C"
                if self.packets
                else "нет измерений"
            )
            report = f"Устройств: {self.devices}, пакетов: {self.packets}, {temps}"
        if logger is not None:
            logger.log(LogLevel.INFO, self.name, report)
