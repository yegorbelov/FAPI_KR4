from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Response
from pydantic import BaseModel

router = APIRouter(prefix="/demo/users", tags=["demo-users"])


def get_user_store() -> dict[int, dict]:
    return _default_store


_default_store: dict[int, dict] = {}


def _next_id(store: dict[int, dict]) -> int:
    return max(store.keys(), default=0) + 1


class UserIn(BaseModel):
    username: str
    age: int


class UserOut(BaseModel):
    id: int
    username: str
    age: int


@router.post("/", response_model=UserOut, status_code=201)
def create_user(
    user: UserIn,
    store: Annotated[dict[int, dict], Depends(get_user_store)],
) -> dict:
    user_id = _next_id(store)
    store[user_id] = user.model_dump()
    return {"id": user_id, **store[user_id]}


@router.get("/{user_id}", response_model=UserOut)
def get_user(
    user_id: int,
    store: Annotated[dict[int, dict], Depends(get_user_store)],
) -> dict:
    if user_id not in store:
        raise HTTPException(status_code=404, detail="User not found")
    return {"id": user_id, **store[user_id]}


@router.delete("/{user_id}", status_code=204)
def delete_user(
    user_id: int,
    store: Annotated[dict[int, dict], Depends(get_user_store)],
) -> Response:
    if store.pop(user_id, None) is None:
        raise HTTPException(status_code=404, detail="User not found")
    return Response(status_code=204)
