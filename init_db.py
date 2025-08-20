from db import Base, engine
from models import PredictionRecord

print("📌 Creating tables in RDS...")
Base.metadata.create_all(bind=engine)
print("✅ Done.")

