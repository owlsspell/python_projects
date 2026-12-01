from fastapi import FastAPI, HTTPException, Path, Query, Body, Depends
from typing import Optional, List, Dict, Annotated
from sqlalchemy.orm import Session
from models import Base, User, Post
from database import engine, session_local
from schemas import User as DBUser, UserCreate, PostCreate, PostResponse

app = FastAPI()

Base.metadata.create_all(bind=engine)


def get_db():
    db = session_local()
    try:
        yield db
    finally:
        db.close()


@app.post("/users", response_model=DBUser)
async def create_user(user: UserCreate, db: Session = Depends(get_db)) -> DBUser:
    db_user = User(name=user.name, age=user.age)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


@app.post("/posts", response_model=PostResponse)
async def create_post(post: PostCreate, db: Session = Depends(get_db)) -> PostResponse:
    db_user = db.query(User).filter(User.id == post.author_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")

    db_post = Post(title=post.title, body=post.body, author_id=post.author_id)
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post


@app.get("/posts", response_model=List[PostResponse])
def get_posts(db: Session = Depends(get_db)):
    return db.query(Post).all()


# class User(BaseModel):
#     id: int
#     name: str
#     age: int


# class Post(BaseModel):
#     id: int
#     title: str
#     body: str
#     author: User


# class PostCreate(BaseModel):
#     title: str
#     body: str
#     author_id: int


# class UserCreate(BaseModel):
#     name: Annotated[
#         str,
#         Field(..., title="User name", min_length=2, max_length=20),
#     ]
#     age: Annotated[int, Field(..., title="User age", ge=16, lt=120)]


# @app.get("/")
# def home() -> dict[str, str]:
#     return {"data": "message"}


# users = [
#     {"id": 1, "name": "Alex", "age": 25},
#     {"id": 2, "name": "John", "age": 30},
# ]

# posts = [
#     {"id": 1, "title": "News 1", "body": "Text 1", "author": users[0]},
#     {"id": 2, "title": "News 2", "body": "Text 2", "author": users[1]},
#     {"id": 3, "title": "News 3", "body": "Text 3", "author": users[1]},
#     {"id": 4, "title": "News 4", "body": "Text 4", "author": users[1]},
#     {"id": 5, "title": "News 5", "body": "Text 5", "author": users[1]},
#     {"id": 6, "title": "News 6", "body": "Text 6", "author": users[1]},
# ]


# @app.get("/posts")
# def news() -> List[Post]:
#     # return posts
#     return [Post(**post) for post in posts]


# @app.post("/posts/add")
# async def add_item(post: PostCreate) -> Post:
#     author = next((user for user in users if user["id"] == post.author_id), None)
#     if not author:
#         raise HTTPException(status_code=404, detail="User not found")
#     new_post_id = len(posts) + 1
#     new_post = {
#         "id": new_post_id,
#         "title": post.title,
#         "body": post.body,
#         "author": author,
#     }
#     posts.append(new_post)
#     return Post(**new_post)


# @app.post("/user/add")
# async def user_add(
#     user: Annotated[UserCreate, Body(..., example={"name": "username", "age": 16})],
# ) -> User:
#     new_user_id = len(users) + 1
#     new_user = {
#         "id": new_user_id,
#         "name": user.name,
#         "age": user.age,
#     }
#     users.append(new_user)
#     return User(**new_user)


# @app.get("/posts/{id}")
# def news(id: Annotated[int, Path(..., title="It is post id", ge=1)]) -> Post:
#     for post in posts:
#         if post["id"] == id:
#             return Post(**post)

#     raise HTTPException(status_code=404, detail="Post not found")


# @app.get("/search")
# async def search(
#     post_id: Annotated[Optional[int], Query(title="ID of post to search", ge=1, le=50)],
# ) -> Dict[str, Optional[Post]]:
#     if post_id:
#         for post in posts:
#             if post["id"] == post_id:
#                 return {"data": Post(**post)}
#         raise HTTPException(status_code=404, detail="Post not found")
#     else:
#         return {"data": "None"}
