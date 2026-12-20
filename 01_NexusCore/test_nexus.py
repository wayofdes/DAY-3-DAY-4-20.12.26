from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import Mock

from nexus.app.main import (
    CompositeLogger,
    ControlService,
    FileLogger,
    InMemoryDeviceRepo,
    MetricsCollectorPlugin,
    MockCommandDispatcher,
    SyncEventBus,
    TelemetryService,
)
from nexus.core.contracts import LogLevel
from nexus.core.models import Device, DeviceCommand, TelemetryPacket
from nexus.core.result import Result


class Checks(TestCase):
    def setUp(self):
        self.repo = InMemoryDeviceRepo()
        self.bus = SyncEventBus()
        self.log = Mock()
        self.events = []
        self.bus.subscribe("command.dispatched", self.events.append)
        self.dispatcher = Mock(wraps=MockCommandDispatcher())
        self.control = ControlService(self.repo, self.dispatcher, self.bus, self.log)
        self.command = DeviceCommand("A", "REBOOT", "user")
        self.telemetry = TelemetryService(self.repo, self.bus, self.log)

    def test_denied(self):
        self.assertFalse(self.control.send(self.command).is_ok)
        self.repo.save(Device("A", "Server"))
        self.assertFalse(self.control.send(self.command).is_ok)
        self.dispatcher.dispatch.assert_not_called()
        self.assertFalse(self.events)

    def test_audit(self):
        self.telemetry.register_device("A", "Server")
        self.assertTrue(self.control.send(self.command).is_ok)
        self.dispatcher.dispatch.return_value = Result.fail("error")
        self.assertFalse(self.control.send(self.command).is_ok)
        self.assertEqual([e.payload for e in self.events], ["A:REBOOT:user"])

    def test_metrics(self):
        m = MetricsCollectorPlugin()
        m.initialize(self.bus, self.log)
        self.telemetry.register_device("A", "Server")
        for temp, volts in [(10, 12), (-3, 12), (90, 49)]:
            self.telemetry.process_packet(TelemetryPacket("A", temp, volts, 0))
        m.shutdown()
        self.assertEqual((m.devices, m.packets, m.low, m.high), (1, 2, -3, 10))
        self.assertIn("min -3", self.log.log.call_args.args[-1])

    def test_logging(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "test.log"
            out = CompositeLogger()
            out.add_logger(FileLogger(str(path)))
            out.add_logger(self.log)
            with ThreadPoolExecutor(4) as pool:
                list(
                    pool.map(
                        lambda i: out.log(LogLevel.INFO, "test", str(i)), range(100)
                    )
                )
            lines = path.read_text(encoding="utf8").splitlines()
            self.assertEqual(
                sorted(int(x.split()[-1]) for x in lines), list(range(100))
            )
            self.assertEqual(self.log.log.call_count, 100)
