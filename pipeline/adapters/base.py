from abc import ABC, abstractmethod
from itertools import chain


class BaseAdapter(ABC):
    @abstractmethod
    async def get_listings[TOut](self) -> list[TOut]:
        ...

    @abstractmethod
    async def get_data[TOut](self, url) -> list[TOut]:
        ...

    @staticmethod
    @abstractmethod
    async def sync_data[TOut](data) -> TOut:
        ...

    async def __call__(self):
        listings = await self.get_listings()
        data = list(chain(*[await self.get_data(listing) for listing in listings]))
        result = await self.sync_data(data)
        return result
