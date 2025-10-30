from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime
from src.db.session import Base

class MarketplaceTemplate(Base):
    __tablename__ = "marketplace_templates"
    id = Column(Integer, primary_key=True, index=True)
    marketplace = Column(String, unique=True)
    attributes_json = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

class SellerFile(Base):
    __tablename__ = "seller_files"
    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String)
    columns_json = Column(Text)
    row_count = Column(Integer)
    uploaded_at = Column(DateTime, default=datetime.utcnow)

class Mapping(Base):
    __tablename__ = "mappings"
    id = Column(Integer, primary_key=True, index=True)
    marketplace = Column(String)
    seller_file = Column(String)
    mapping_json = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
