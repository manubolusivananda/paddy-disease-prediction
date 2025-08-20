from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Hardcoded RDS credentials
HOST = "database-1.c32awucyihk7.us-west-1.rds.amazonaws.com"
PORT = "3306"
USER = "admin"
PASSWORD = "manubolusivananda"
DB = "paddy_disease"   # ⚠️ Better to use `paddy_db` if you created it inside RDS

# SQLAlchemy connection string for MySQL (PyMySQL driver)

# Create engine
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
)

# Create session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for models
Base = declarative_base()

