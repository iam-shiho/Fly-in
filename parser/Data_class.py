from enum import Enum
from pydantic import BaseModel, Field, ValidationError, model_validator
from dataclasses import dataclass


class ZoneType(Enum):
    NORMAL = "normal"
    BLOCKED = "blocked"
    RESTRICTED = "Restricted"
    PRIORITY = "priotity"


class Hub(BaseModel):
    name: str = Field(pattern=r"^[^\s-]+$")
    x: int = Field(ge=0)
    y: int = Field(ge=0)
    zone_type: ZoneType = Field(default=ZoneType.NORMAL)
    color: ColorType = Field(default=none)
    max_drones: int = Field(default=1, ge=1)


class Connection(BaseModel):
    name1: str = Field()
    name2: str = Field()
    max_link_capacity: int = Field(default=1, ge=1)


@dataclass
class Config:
    nb_drones: int = Field(ge=1)
    start: Hub
    end: Hub
    hub: list[Hub]
    connection: list[Connection]
