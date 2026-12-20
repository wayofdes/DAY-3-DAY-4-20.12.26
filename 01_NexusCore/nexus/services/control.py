from nexus.core.contracts import (
    ICommandDispatcher,
    IDeviceRepository,
    IEventBus,
    ILogger,
    LogLevel,
)
from nexus.core.models import DeviceCommand, DeviceStatus, DomainEvent
from nexus.core.result import Result


class ControlService:
    def __init__(
        self,
        repo: IDeviceRepository,
        dispatcher: ICommandDispatcher,
        bus: IEventBus,
        logger: ILogger,
    ) -> None:
        self.repo, self.dispatcher, self.bus, self.logger = (
            repo,
            dispatcher,
            bus,
            logger,
        )

    def send(self, command: DeviceCommand) -> Result[None]:
        found = self.repo.find_by_id(command.device_id)
        audit = f"{command.device_id}:{command.command_name}:{command.issued_by}"
        result: Result[None]
        if not found.is_ok:
            result = Result.fail(found.error)
        elif found.value.status == DeviceStatus.OFFLINE:
            result = Result.fail("Устройство отключено")
        else:
            result = self.dispatcher.dispatch(command)
        if result.is_ok:
            self.logger.log(LogLevel.INFO, "CommandAudit", audit)
            self.bus.publish(DomainEvent("command.dispatched", audit))
        else:
            self.logger.log(LogLevel.WARN, "CommandAudit", f"{audit} — {result.error}")
        return result
