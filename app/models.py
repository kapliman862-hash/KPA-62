import uuid
from datetime import datetime, date
from sqlalchemy import (
    Boolean,
    CheckConstraint,
    Column,
    Date,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.orm import relationship
from app.database import Base
from app.utils.timezone import now_wib


def generate_uuid() -> str:
    return str(uuid.uuid4())


class User(Base):
    __tablename__ = "users"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    username = Column(String(50), unique=True, nullable=False, index=True)
    email = Column(String(120), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    full_name = Column(String(120), nullable=False, default="Pengguna")
    monthly_budget = Column(Float, nullable=False, default=3000000.0)
    is_active = Column(Boolean, nullable=False, default=True)
    created_at = Column(DateTime(timezone=True), default=now_wib, nullable=False)
    updated_at = Column(DateTime(timezone=True), default=now_wib, onupdate=now_wib, nullable=False)

    transactions = relationship("Transaction", back_populates="user", cascade="all, delete-orphan")
    categories = relationship("Category", back_populates="user", cascade="all, delete-orphan")
    budgets = relationship("Budget", back_populates="user", cascade="all, delete-orphan")
    telegram_setting = relationship("TelegramSetting", back_populates="user", uselist=False, cascade="all, delete-orphan")
    notification_setting = relationship("NotificationSetting", back_populates="user", uselist=False, cascade="all, delete-orphan")


class Category(Base):
    __tablename__ = "categories"
    __table_args__ = (
        CheckConstraint("type IN ('income', 'expense')", name="ck_category_type"),
        UniqueConstraint("user_id", "name", "type", name="uq_user_category_name_type"),
    )

    id = Column(String(36), primary_key=True, default=generate_uuid)
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(80), nullable=False)
    type = Column(String(20), nullable=False)  # 'income' or 'expense'
    icon = Column(String(20), nullable=False, default="tag")
    color = Column(String(20), nullable=False, default="#6366f1")
    is_default = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime(timezone=True), default=now_wib, nullable=False)

    user = relationship("User", back_populates="categories")
    transactions = relationship("Transaction", back_populates="category")


class Transaction(Base):
    __tablename__ = "transactions"
    __table_args__ = (
        CheckConstraint("type IN ('income', 'expense')", name="ck_transaction_type"),
        CheckConstraint("amount > 0", name="ck_transaction_amount_positive"),
        CheckConstraint("source IN ('telegram', 'web')", name="ck_transaction_source"),
    )

    id = Column(String(36), primary_key=True, default=generate_uuid)
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    category_id = Column(String(36), ForeignKey("categories.id", ondelete="SET NULL"), nullable=True, index=True)
    type = Column(String(20), nullable=False, index=True)  # 'income' | 'expense'
    amount = Column(Float, nullable=False)
    description = Column(String(255), nullable=False)
    transaction_date = Column(Date, nullable=False, index=True)
    transaction_time = Column(String(8), nullable=False)  # HH:MM:SS
    source = Column(String(20), nullable=False, default="web")  # 'telegram' | 'web'
    telegram_message_id = Column(String(64), nullable=True)
    created_at = Column(DateTime(timezone=True), default=now_wib, nullable=False)
    updated_at = Column(DateTime(timezone=True), default=now_wib, onupdate=now_wib, nullable=False)

    user = relationship("User", back_populates="transactions")
    category = relationship("Category", back_populates="transactions")


class Budget(Base):
    __tablename__ = "budgets"
    __table_args__ = (
        CheckConstraint("monthly_limit >= 0", name="ck_budget_non_negative"),
        UniqueConstraint("user_id", "month_year", name="uq_user_month_budget"),
    )

    id = Column(String(36), primary_key=True, default=generate_uuid)
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    month_year = Column(String(7), nullable=False, index=True)  # YYYY-MM
    monthly_limit = Column(Float, nullable=False, default=3000000.0)
    alert_threshold_pct = Column(Integer, nullable=False, default=80)
    created_at = Column(DateTime(timezone=True), default=now_wib, nullable=False)
    updated_at = Column(DateTime(timezone=True), default=now_wib, onupdate=now_wib, nullable=False)

    user = relationship("User", back_populates="budgets")


class TelegramSetting(Base):
    __tablename__ = "telegram_settings"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, unique=True)
    telegram_user_id = Column(String(64), nullable=True, index=True)
    telegram_username = Column(String(80), nullable=True)
    chat_id = Column(String(64), nullable=True)
    is_active = Column(Boolean, nullable=False, default=True)
    bot_enabled = Column(Boolean, nullable=False, default=True)
    updated_at = Column(DateTime(timezone=True), default=now_wib, onupdate=now_wib, nullable=False)

    user = relationship("User", back_populates="telegram_setting")


class NotificationSetting(Base):
    __tablename__ = "notification_settings"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, unique=True)
    daily_report_enabled = Column(Boolean, nullable=False, default=True)
    daily_report_time = Column(String(5), nullable=False, default="21:00")
    weekly_report_enabled = Column(Boolean, nullable=False, default=True)
    weekly_report_day = Column(String(10), nullable=False, default="sun")
    weekly_report_time = Column(String(5), nullable=False, default="20:00")
    monthly_report_enabled = Column(Boolean, nullable=False, default=True)
    monthly_report_time = Column(String(5), nullable=False, default="20:00")
    budget_alert_enabled = Column(Boolean, nullable=False, default=True)
    updated_at = Column(DateTime(timezone=True), default=now_wib, onupdate=now_wib, nullable=False)

    user = relationship("User", back_populates="notification_setting")


class SupportTicket(Base):
    __tablename__ = "support_tickets"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    category = Column(String(60), nullable=False)
    title = Column(String(160), nullable=False)
    description = Column(Text, nullable=False)
    attachment_name = Column(String(255), nullable=True)
    attachment_data = Column(Text, nullable=True)
    status = Column(String(20), nullable=False, default="open")
    created_at = Column(DateTime(timezone=True), default=now_wib, nullable=False)


class UserFeedback(Base):
    __tablename__ = "user_feedbacks"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    feedback_type = Column(String(30), nullable=False, default="suggestion")
    rating = Column(Integer, nullable=False, default=5)
    message = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), default=now_wib, nullable=False)
