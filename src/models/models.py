from dataclasses import dataclass
from typing import Optional


@dataclass
class Tariff:
    name: str
    channels: Optional[int]
    speed: int
    price: int

    def to_dictionary(self) -> dict:
        return {
            "Название тарифа": self.name,
            "Количество каналов": self.channels,
            "Скорость доступа": self.speed,
            "Абонентская плата": self.price
        }