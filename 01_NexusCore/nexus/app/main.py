from nexus.app.container import ServiceContainer
from nexus.core.contracts import (
    ICommandDispatcher,
    IDeviceRepository,
    IEventBus,
    ILogger,
)
from nexus.core.models import DeviceCommand, TelemetryPacket
from nexus.infra.console_logger import ConsoleLogger
from nexus.infra.dispatcher import MockCommandDispatcher
from nexus.infra.loggers import CompositeLogger, FileLogger
from nexus.infra.memory_device_repo import InMemoryDeviceRepo
from nexus.infra.sync_event_bus import SyncEventBus
from nexus.plugins.metrics import MetricsCollectorPlugin
from nexus.plugins.threshold_alert_plugin import ThresholdAlertPlugin
from nexus.services.control import ControlService
from nexus.services.telemetry_service import TelemetryService


def main() -> None:
    # 1. Инициализация DI-контейнера и регистрация инфраструктурных модулей
    container = ServiceContainer()
    output = CompositeLogger()
    output.add_logger(ConsoleLogger())
    output.add_logger(FileLogger("nexus.log"))
    logger = container.register_singleton(ILogger, output)
    bus = container.register_singleton(IEventBus, SyncEventBus())
    repo = container.register_singleton(IDeviceRepository, InMemoryDeviceRepo())
    # 2. Регистрация сервисов бизнес-логики
    telemetry = container.register_singleton(
        TelemetryService,
        TelemetryService(repo=repo, bus=bus, logger=logger),
    )
    # 3. Подключение независимых плагинов
    container.add_plugin(ThresholdAlertPlugin(critical_temp=80.0))
    dispatcher = container.register_singleton(
        ICommandDispatcher, MockCommandDispatcher()
    )
    control = container.register_singleton(
        ControlService, ControlService(repo, dispatcher, bus, logger)
    )
    container.add_plugin(MetricsCollectorPlugin())
    container.start_plugins()
    try:
        telemetry.register_device("SRV-01", "Главный вычислительный узел")
        telemetry.process_packet(TelemetryPacket("SRV-01", 45.2, 12.1, 1700000100))
        telemetry.process_packet(TelemetryPacket("SRV-01", 84.7, 12.0, 1700000200))
        control.send(DeviceCommand("SRV-01", "COOLING_ON", "operator"))
    finally:
        container.stop_plugins()


if __name__ == "__main__":
    main()
