import asyncio
from typing import Any, Callable, Optional

import nats
from nats.aio.client import Client as NATS
from nats.aio.errors import ErrConnectionClosed, ErrTimeout, ErrNoServers

from app.config.config import settings

class NATSService:
    def __init__(self):
        self._url = settings.nats_url
        self._client: Optional[NATS] = None
        self._connected = False

    async def connect(self) -> None:
        """
        Establish connection to NATS server.
        """
        if self._connected:
            return
        
        try:
            self._client = await nats.connect(self._url)
            self._connected = True
            print(f"Connected to NATS at {self._url}")
        except Exception as e:
            print(f"Failed to connect to NATS: {e}")
            raise e

    async def disconnect(self) -> None:
        """
        Close connection to NATS server.
        """
        if self._client and self._connected:
            await self._client.close()
            self._connected = False
            print("Disconnected from NATS")

    async def publish(self, subject: str, data: bytes) -> None:
        """
        Publish data to a subject.
        """
        if not self._connected:
            await self.connect()
            
        try:
            await self._client.publish(subject, data)
        except (ErrConnectionClosed, ErrTimeout, ErrNoServers) as e:
            print(f"Failed to publish to {subject}: {e}")
            raise

    async def subscribe(self, subject: str, queue: str = "", callback: Callable[[Any], Any] = None) -> None:
        """
        Subscribe to a subject.
        """
        if not self._connected:
            await self.connect()
            
        try:
            await self._client.subscribe(subject, queue=queue, cb=callback)
        except (ErrConnectionClosed, ErrTimeout, ErrNoServers) as e:
            print(f"Failed to subscribe to {subject}: {e}")
            raise

    async def request(self, subject: str, data: bytes, timeout: float = 0.5) -> Any:
        """
        Send a request and wait for a response.
        """
        if not self._connected:
            await self.connect()
            
        try:
            response = await self._client.request(subject, data, timeout=timeout)
            return response
        except (ErrConnectionClosed, ErrTimeout, ErrNoServers) as e:
            print(f"Failed to send request to {subject}: {e}")
            raise

    @property
    def is_connected(self) -> bool:
        """
        Check if the client is connected.
        """
        return self._connected

    async def __aenter__(self):
        await self.connect()
        return self

    async def __aexit__(self, exc_type, exc_value, traceback):
        await self.disconnect()