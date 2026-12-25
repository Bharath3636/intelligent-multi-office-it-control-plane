from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator


Site = Literal["Phoenix", "Memphis", "New York"]

EmploymentType = Literal["employee", "contractor"]


class EmployeeCreate(BaseModel):

    full_name: str = Field(min_length=2, max_length=100)

    email: str = Field(
        max_length=150,
        pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
    )

    department: str = Field(min_length=2, max_length=100)

    job_title: str = Field(min_length=2, max_length=100)

    site: Site

    employment_type: EmploymentType = "employee"

    @field_validator("email", mode="before")
    @classmethod
    def normalize_email(cls, value):
        if isinstance(value, str):
            return value.strip().lower()
        return value


class EmployeeResponse(EmployeeCreate):

    id: int
    status: str

    model_config = ConfigDict(from_attributes=True)