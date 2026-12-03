from datetime import date, datetime
from typing import Literal, Optional, List
from pydantic import BaseModel, EmailStr, Field, field_validator


# --- Auth ---
class UserRegister(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: str = Field(..., min_length=5, max_length=120)
    password: str = Field(..., min_length=6, max_length=128)
    full_name: str = Field(default="Pengguna", min_length=1, max_length=120)


class UserLogin(BaseModel):
    username: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: "UserOut"


class UserOut(BaseModel):
    id: str
    username: str
    email: str
    full_name: str
    monthly_budget: float
    created_at: datetime

    model_config = {"from_attributes": True}


class UserProfileUpdate(BaseModel):
    full_name: Optional[str] = Field(None, min_length=1, max_length=120)
    email: Optional[str] = Field(None, min_length=5, max_length=120)
    current_password: Optional[str] = None
    new_password: Optional[str] = Field(None, min_length=6, max_length=128)


# --- Categories ---
class CategoryCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=80)
    type: Literal["income", "expense"]
    icon: str = Field(default="tag", max_length=20)
    color: str = Field(default="#6366f1", max_length=20)


class CategoryOut(BaseModel):
    id: str
    name: str
    type: str
    icon: str
    color: str
    is_default: bool

    model_config = {"from_attributes": True}


# --- Transactions ---
class TransactionCreate(BaseModel):
    type: Literal["income", "expense"]
    amount: float = Field(..., gt=0, description="Nominal harus lebih besar dari 0")
    category_id: Optional[str] = None
    category_name: Optional[str] = None
    description: str = Field(..., min_length=1, max_length=255)
    transaction_date: Optional[date] = None
    transaction_time: Optional[str] = None
    source: Literal["telegram", "web"] = "web"

    @field_validator("description")
    @classmethod
    def clean_description(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("Deskripsi tidak boleh kosong")
        return v


class TransactionUpdate(BaseModel):
    type: Optional[Literal["income", "expense"]] = None
    amount: Optional[float] = Field(None, gt=0)
    category_id: Optional[str] = None
    description: Optional[str] = Field(None, min_length=1, max_length=255)
    transaction_date: Optional[date] = None
    transaction_time: Optional[str] = None


class TransactionOut(BaseModel):
    id: str
    user_id: str
    category_id: Optional[str]
    category_name: Optional[str] = None
    category_color: Optional[str] = None
    type: str
    amount: float
    description: str
    transaction_date: date
    transaction_time: str
    source: str
    created_at: datetime

    model_config = {"from_attributes": True}


# --- Budget & Settings ---
class BudgetUpdate(BaseModel):
    monthly_limit: float = Field(..., ge=0)
    alert_threshold_pct: int = Field(default=80, ge=1, le=100)


class BudgetOut(BaseModel):
    month_year: str
    monthly_limit: float
    alert_threshold_pct: int

    model_config = {"from_attributes": True}


class TelegramSettingUpdate(BaseModel):
    telegram_user_id: Optional[str] = Field(None, max_length=64)
    telegram_username: Optional[str] = Field(None, max_length=80)
    chat_id: Optional[str] = Field(None, max_length=64)
    is_active: Optional[bool] = None
    bot_enabled: Optional[bool] = None


class TelegramSettingOut(BaseModel):
    telegram_user_id: Optional[str]
    telegram_username: Optional[str]
    chat_id: Optional[str]
    is_active: bool
    bot_enabled: bool
    token_configured: bool = False

    model_config = {"from_attributes": True}


class NotificationSettingUpdate(BaseModel):
    daily_report_enabled: Optional[bool] = None
    daily_report_time: Optional[str] = Field(None, pattern=r"^\d{2}:\d{2}$")
    weekly_report_enabled: Optional[bool] = None
    weekly_report_day: Optional[str] = None
    weekly_report_time: Optional[str] = Field(None, pattern=r"^\d{2}:\d{2}$")
    monthly_report_enabled: Optional[bool] = None
    monthly_report_time: Optional[str] = Field(None, pattern=r"^\d{2}:\d{2}$")
    budget_alert_enabled: Optional[bool] = None


class NotificationSettingOut(BaseModel):
    daily_report_enabled: bool
    daily_report_time: str
    weekly_report_enabled: bool
    weekly_report_day: str
    weekly_report_time: str
    monthly_report_enabled: bool
    monthly_report_time: str
    budget_alert_enabled: bool

    model_config = {"from_attributes": True}
