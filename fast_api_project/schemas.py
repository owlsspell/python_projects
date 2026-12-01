from pydantic import BaseModel, ConfigDict


class UserBase(BaseModel):
    name: str
    age: int


class User(UserBase):
    id: int

    model_config = ConfigDict(from_attributes=True)


class UserCreate(UserBase):
    pass


class PostBase(BaseModel):
    title: str
    body: str
    author_id: int


class PostResponse(PostBase):
    id: int
    author: User

    model_config = ConfigDict(from_attributes=True)


class PostCreate(PostBase):
    pass
