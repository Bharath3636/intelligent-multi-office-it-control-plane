from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Employee(Base):
    __tablename__ = "employees"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    full_name: Mapped[str] = mapped_column(String(100))

    email: Mapped[str] = mapped_column(
        String(150),
        unique=True,
        index=True
    )

    department: Mapped[str] = mapped_column(String(100))

    job_title: Mapped[str] = mapped_column(String(100))

    site: Mapped[str] = mapped_column(
        String(50),
        index=True
    )

    employment_type: Mapped[str] = mapped_column(
        String(30),
        default="employee"
    )

    status: Mapped[str] = mapped_column(
        String(30),
        default="pending"
    )