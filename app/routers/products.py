from decimal import Decimal
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, ConfigDict
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_async_session
from app.models import Product

router = APIRouter(prefix="/products", tags=["products"])


class ProductOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    price: Decimal
    count: int
    description: str


@router.get("", response_model=list[ProductOut])
async def list_products(
    session: Annotated[AsyncSession, Depends(get_async_session)],
) -> list[Product]:
    result = await session.scalars(select(Product).order_by(Product.id))
    return list(result.all())


@router.get("/{product_id}", response_model=ProductOut)
async def get_product(
    product_id: int,
    session: Annotated[AsyncSession, Depends(get_async_session)],
) -> Product:
    product = await session.get(Product, product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product
