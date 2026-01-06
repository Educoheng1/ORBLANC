from sqlalchemy import select
from app.db.session import SessionLocal
from app.models.product import Product, ProductVariant, ProductImage

def main():
    db = SessionLocal()
    try:
        # don't duplicate if already seeded
        existing = db.execute(select(Product).limit(1)).scalars().first()
        if existing:
            print("Products already exist, skipping seed.")
            return

        p = Product(
            title="Aviv Set",
            description="Or Blanc - earrings + necklace set.",
            active=True,
        )

        p.images = [
            ProductImage(url="https://example.com/aviv-1.jpg", position=0),
            ProductImage(url="https://example.com/aviv-2.jpg", position=1),
        ]

        p.variants = [
            ProductVariant(sku="OB-AVIV-NECK-001", title="Necklace", price_cents=8900, currency="USD", active=True),
            ProductVariant(sku="OB-AVIV-EARR-001", title="Earrings", price_cents=6900, currency="USD", active=True),
        ]

        db.add(p)
        db.commit()
        db.refresh(p)
        print(f"Seeded product id={p.id}")
    finally:
        db.close()

if __name__ == "__main__":
    main()
