"""Pydantic v2 schemas for the ``/posts`` resource."""

from pydantic import BaseModel, ConfigDict, Field, TypeAdapter


class Post(BaseModel):
    """A post returned by ``GET /posts/{id}``."""

    model_config = ConfigDict(extra="forbid")

    user_id: int = Field(alias="userId", gt=0)
    id: int = Field(gt=0)
    title: str = Field(min_length=1)
    body: str = Field(min_length=1)


PostList = TypeAdapter(list[Post])
