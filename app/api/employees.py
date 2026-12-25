from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.employee import Employee
from app.models.schemas import (
    EmployeeCreate,
    EmployeeResponse,
    Site
)


router = APIRouter(
    prefix="/employees",
    tags=["Employee Management"]
)


@router.post(
    "/",
    response_model=EmployeeResponse,
    status_code=201
)
def create_employee(
    employee: EmployeeCreate,
    db: Session = Depends(get_db)
):

    existing = db.scalar(
        select(Employee).where(
            Employee.email == employee.email
        )
    )

    if existing:
        raise HTTPException(
            status_code=409,
            detail="Employee email already exists"
        )

    new_employee = Employee(
        **employee.model_dump(),
        status="pending"
    )

    db.add(new_employee)

    try:
        db.commit()
        db.refresh(new_employee)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Employee record conflicts with existing data"
        )

    return new_employee


@router.get("/", response_model=list[EmployeeResponse])
def list_employees(
    site: Site | None = None,
    db: Session = Depends(get_db)
):

    query = select(Employee)

    if site:
        query = query.where(Employee.site == site)

    query = query.order_by(Employee.id)

    return db.scalars(query).all()


@router.get("/{employee_id}", response_model=EmployeeResponse)
def get_employee(
    employee_id: int,
    db: Session = Depends(get_db)
):

    employee = db.get(Employee, employee_id)

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return employee