from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String
from decimal import Decimal
from sqlalchemy import Numeric, ForeignKey
from database import Base
from datetime import datetime
from sqlalchemy import DateTime

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    username: Mapped[str] = mapped_column(String(50), unique=True, index=True)
    email: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)

    # 1-to-1 relationship (user → bank account)
    bank_account = relationship("BankAccount", back_populates="user", uselist=False)


class BankAccount(Base):
    __tablename__ = "bank_accounts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("users.id", ondelete="CASCADE"),
        unique=True,     # ensures each user has exactly one bank account
        nullable=False
    )
    balance: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        default=Decimal("0.00"),
        nullable=False
    )

    user = relationship("User", back_populates="bank_account")
    transactions = relationship(
        "TransactionRecord",
        back_populates="bank_account",
        cascade="all, delete-orphan"
    )

class TransactionRecord(Base):
    __tablename__ = "transaction_records"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    bank_account_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("bank_accounts.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )
    type: Mapped[str] = mapped_column(String(20), nullable=False)   # "DEPOSIT" or "WITHDRAW"
    amount: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        default=datetime.utcnow
    )

    bank_account = relationship("BankAccount", back_populates="transactions")
