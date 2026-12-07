
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Lokasi database SQLite
SQLALCHEMY_DATABASE_URL = "sqlite:///./todo.db"

# Membuat koneksi database
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Membuat session database
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Membuat base untuk model database
Base = declarative_base()


# Dependency untuk mengakses database
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
