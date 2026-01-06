from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, selectinload
from sqlalchemy import select

from app.core.deps import get_db
from app.models.product import Product
from app.schemas.product import ProductOut

router = APIRouter(prefix="/products", tags=["products"])

@router.get("/slug/{slug}", response_model=ProductOut)
def get_product_by_slug(slug: str, db: Session = Depends(get_db)):
    stmt = (
        select(Product)
        .where(Product.slug == slug, Product.active == True)
        .options(
            selectinload(Product.images),
            selectinload(Product.variants),
        )
    )
    product = db.execute(stmt).scalars().first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.get("", response_model=list[ProductOut])
def list_products(db: Session = Depends(get_db)):
    stmt = (
        select(Product)
        .where(Product.active == True)
        .options(
            selectinload(Product.images),
            selectinload(Product.variants),
        )
    )
    return db.execute(stmt).scalars().all()

@router.get("/{product_id}", response_model=ProductOut)
def get_product(product_id: int, db: Session = Depends(get_db)):
    stmt = (
        select(Product)
        .where(Product.id == product_id, Product.active == True)
        .options(
            selectinload(Product.images),
            selectinload(Product.variants),
        )
    )
    product = db.execute(stmt).scalars().first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product
