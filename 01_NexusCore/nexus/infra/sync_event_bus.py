import threading
from collections import defaultdict

from nexus.core.contracts import EventHandler
from nexus.core.models import DomainEvent


class SyncEventBus:
    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._subscribers: dict[str, list[EventHandler]] = defaultdict(list)

    def subscribe(self, topic: str, handler: EventHandler) -> None:
        with self._lock:
            self._subscribers[topic].append(handler)

    def publish(self, event: DomainEvent) -> None:
        with self._lock:
            # Копируем список подписчиков, чтобы избежать взаимной блокировки (deadlock)
            handlers_copy = list(self._subscribers.get(event.topic, []))
        for handler in handlers_copy:
            handler(event)
