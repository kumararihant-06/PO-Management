from sqlalchemy import Column, Integer, String, Numeric, Boolean, Text, ForeignKey, Enum, TIMESTAMP
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from database import Base

#----Status Enum -------
class POStatus(str,enum.Enum):
    DRAFT = "DRAFT"
    PENDING = "PENDING"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    DELIVERED = "DELIVERED"

#---- Vendor ------
class Vendor(Base):
    __tablename__ = "vendors"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    phone = Column(String(20))
    address = Column(Text)
    rating = Column(Numeric(2, 1), default = 3.0)
    is_active = Column(Boolean, default=True)
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())
    updated_at = Column(TIMESTAMP(timezone=True), server_default=func.now(), onupdate=func.now())

    purchase_orders = relationship("PurchaseOrder", back_populates="vendor")

#---- Product -------

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    sku = Column(String(100), unique=True, nullable=False)
    category = Column(String(100))
    unit_price = Column(Numeric(12,2), nullable= False)
    stock_level = Column(Integer, default=0)
    unit= Column(String(50), default="pcs")
    is_active = Column(Boolean, default=True)
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())
    updated_at = Column(TIMESTAMP(timezone=True), server_default=func.now(), onupdate=func.now())

    po_items = relationship("POItem", back_populates="product")

#---- Purchase Order -----
class PurchaseOrder(Base):
    __tablename__ = "purchase_orders"

    id = Column(Integer, primary_key=True, index=True)
    reference_no = Column(String(50), unique=True, nullable=False)
    vendor_id = Column(Integer, ForeignKey("vendors.id"), nullable=False)
    subtotal = Column(Numeric(14,2), default = 0.00)
    tax_rate = Column(Numeric(5,2), default=5.00)
    tax_amount = Column(Numeric(14, 2), default=0.00)
    total_amount = Column(Numeric(14,2), default=0.00)
    status = Column(Enum(POStatus), default= POStatus.DRAFT)
    notes = Column(Text)
    created_by = Column(String(255))
    created_by = Column(TIMESTAMP(timezone=True), server_default=func.now())
    updated_by = Column(TIMESTAMP(timezone=True), server_default=func.now(), onupdate=func.now())

    vendor = relationship("Vendor", back_populates="purchase_orders")
    items = relationship("POItem", back_populates="purchase_order", cascade="all, delete-orphan")


#---- PO Line Item ----------
class POItem(Base):
    __tablename__ = "po_items"

    id = Column(Integer, primary_key=True, index=True)
    po_id = Column(Integer, ForeignKey("purchase_orders.id", ondelete="CASCADE"), nullable=False)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    quantity = Column(Integer, nullable=False)
    unit_price = Column(Numeric(12,2),nullable=False)
    line_total = Column(Numeric(14,2))
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())

    purchase_order = relationship("PurchaseOrder", back_populates="items")
    product = relationship("Product", back_populates="po_items")
