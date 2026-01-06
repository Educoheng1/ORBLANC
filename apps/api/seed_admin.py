from sqlalchemy import select
from app.db.session import SessionLocal
from app.models.user import User
from app.core.security import hash_password

def main():
    db = SessionLocal()
    try:
        email = "admin@orblanc.com"
        existing = db.execute(select(User).where(User.email == email)).scalars().first()
        if existing:
            print("Admin already exists")
            return

        admin = User(
            email=email,
            password_hash=hash_password("admin123"),
            is_admin=True,
        )
        db.add(admin)
        db.commit()
        print("Admin created: admin@orblanc.com / admin123")
    finally:
        db.close()

if __name__ == "__main__":
    main()

