from pydantic import BaseModel

class ProductImageOut(BaseModel):
    id: int
    url: str
    position: int

    class Config:
        from_attributes = True

class ProductVariantOut(BaseModel):
    id: int
    sku: str
    title: str
    price_cents: int
    currency: str
    active: bool

    class Config:
        from_attributes = True

class ProductOut(BaseModel):
    id: int
    title: str
    slug: str
    description: str | None
    active: bool
    images: list[ProductImageOut] = []
    variants: list[ProductVariantOut] = []

    class Config:
        from_attributes = True
