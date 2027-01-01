
from app.database.connection import get_engine
from app.database.models import Base


def initialize_database():
    engine = get_engine()
    Base.metadata.create_all(bind=engine)
    print("Database initialized successfully!")


if __name__ == "__main__":
    initialize_database()
