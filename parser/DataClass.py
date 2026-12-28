from enum import Enum
from pydantic import BaseModel, Field, ValidationError, model_validator


class ZoneType(Enum):
    NORMAL = "normal"
    BLOCKED = "blocked"
    RESTRICTED = "restricted"
    PRIORITY = "priority"


class Hub(BaseModel):
    name: str = Field(pattern=r"^[^\s-]+$")
    x: int
    y: int
    zone_type: ZoneType = Field(default=ZoneType.NORMAL)
    color: str | None = Field(default=None)
    max_drones: int = Field(default=1, ge=1)


class Connection(BaseModel):
    name1: str
    name2: str
    max_link_capacity: int = Field(default=1, ge=1)


class Config(BaseModel):
    nb_drones: int = Field(ge=1)
    start: Hub
    end: Hub
    hub: list[Hub]
    connection: list[Connection]
