from sqlalchemy import Column, Integer, String, Enum
from sqlalchemy.orm import declarative_base
import enum

Base = declarative_base()

class RoleEnum(str, enum.Enum):
    super_admin = "super_admin"
    material_team = "material_team"
    sales_team = "sales_team"
    production_team = "production_team"
    procurement_team = "procurement_team"
    auditor = "auditor"
    director_viewer = "director_viewer"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String)
    role = Column(Enum(RoleEnum), nullable=False)
    
