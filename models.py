from sqlalchemy import Column, Integer, String, DateTime, Text, func
from db import Base

# Prediction records table
class PredictionRecord(Base):
    __tablename__ = "predictions"   # Table name in RDS

    id = Column(Integer, primary_key=True, index=True)
    farmer_name = Column(String(100), nullable=False)
    location = Column(String(100), nullable=False)
    predicted_label = Column(String(100), nullable=False)
    recommendation = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

