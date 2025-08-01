from sqlalchemy import (
    create_engine, Column, String, Integer, Boolean, Date, Text,
    ForeignKey, TIMESTAMP, func
)
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import relationship

Base = declarative_base()

class FG(Base):
    __tablename__ = 'FG'

    item_name = Column(String(255), nullable=False)
    sku = Column(String(50), primary_key=True)
    client_name = Column(String(255), nullable=False)

    # relationship for reverse lookup (optional)
    multi_fgs = relationship("MultiFG", back_populates="fg")

class RM(Base):
    __tablename__ = 'RM_table'

    sku_code = Column(String(50), primary_key=True)
    item_name = Column(String(255), nullable=False)
    current_price = Column(Integer, nullable=False)
    unit = Column(String(50), nullable=False)

class BOQ(Base):
    __tablename__ = 'BOQ_for_MultiFG'

    order_no = Column(String(255), primary_key=True)
    quantity = Column(Integer, nullable=False)

    multi_fgs = relationship("MultiFG", back_populates="boq")

class MultiFG(Base):
    __tablename__ = 'mutlti_FG'

    sr_no = Column(Integer, primary_key=True, autoincrement=True)
    order_no = Column(String(255), ForeignKey("BOQ_for_MultiFG.order_no"))
    name_of_fg = Column(String(255), nullable=False)
    fg_sku = Column(String(50), ForeignKey("FG.sku"))
    rm_sku_code = Column(String(50), ForeignKey("RM_table.sku_code"))
    unit = Column(String(50), nullable=False)
    total_quantity_required = Column(Integer, nullable=False)
    cost_per_unit = Column(Integer, nullable=False)
    amount = Column(Integer, nullable=False)

    boq = relationship("BOQ", back_populates="multi_fgs")
    fg = relationship("FG", back_populates="multi_fgs")

class FullKittingData(Base):
    __tablename__ = 'Full_Kitting_Data'

    id = Column(Integer, primary_key=True, autoincrement=True)
    order_date = Column(Date)
    order_no = Column(String(255), ForeignKey("BOQ_for_MultiFG.order_no"))
    fg_name = Column(String(255))
    fg_sku = Column(String(50))
    total_quntity = Column(Integer)
    cost_per_unit = Column(Integer)
    unit = Column(Integer)
    rm_sku_code = Column(String(50))
    required_qty = Column(Integer)
    available_qty = Column(Integer)
    is_short = Column(Boolean)

class FullKittingStatus(Base):
    __tablename__ = 'Full_Kitting_Status'

    order_no = Column(String(255), primary_key=True)
    is_fully_kitted = Column(Boolean)
    total_shortages = Column(Integer)
    status_updated_at = Column(TIMESTAMP, server_default=func.now())

class OrderArchive(Base):
    __tablename__ = 'Order_Archive'

    archive_id = Column(Integer, primary_key=True, autoincrement=True)
    order_no = Column(String(255), ForeignKey("BOQ_for_MultiFG.order_no"), nullable=False)
    archived_on = Column(TIMESTAMP, server_default=func.now())
    fg_sku = Column(String(50))
    fg_name = Column(String(255))
    total_quantity = Column(Integer)
    total_shortages = Column(Integer)
    is_fully_kitted = Column(Boolean)
    remarks = Column(Text)
    client_name = Column(String(255)) 