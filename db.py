from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Hardcoded RDS credentials
HOST = "database-1.c32awucyihk7.us-west-1.rds.amazonaws.com"
PORT = "3306"
USER = "admin"
PASSWORD = "manubolusivananda"
DB = "paddy_disease_db"   # ✅ use the DB name you actually created in RDS

# ✅ Build SQLAlchemy connection string
DATABASE_URL = f"mysql+pymysql://{USER}:{PASSWORD}@{HOST}:{PORT}/{DB}"

# ✅ Create engine
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
)

# ✅ Create session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# ✅ Base class for models
Base = declarative_base()

