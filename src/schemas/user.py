"""Pydantic v2 schemas for the ``/users`` resource."""

from pydantic import BaseModel, ConfigDict, Field, TypeAdapter, field_validator


class Geo(BaseModel):
    model_config = ConfigDict(extra="forbid")

    lat: str
    lng: str


class Address(BaseModel):
    model_config = ConfigDict(extra="forbid")

    street: str
    suite: str
    city: str
    zipcode: str
    geo: Geo


class Company(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str
    catch_phrase: str = Field(alias="catchPhrase")
    bs: str


class User(BaseModel):
    """A user returned by ``GET /users/{id}``."""

    model_config = ConfigDict(extra="forbid")

    id: int = Field(gt=0)
    name: str = Field(min_length=1)
    username: str = Field(min_length=1)
    email: str
    address: Address
    phone: str
    website: str
    company: Company

    @field_validator("email")
    @classmethod
    def email_contains_at(cls, value: str) -> str:
        if "@" not in value:
            raise ValueError("email must contain '@'")
        return value


UserList = TypeAdapter(list[User])
