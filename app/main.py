# app/main.py
from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, HTTPException, status, Response
from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import engine, SessionLocal
from app.models import Base
from app.schemas import (
    CustomerCreate,
    CustomerRead,
    CustomerUpdate, 
    OrderCreate,
    OrderRead
)
#from app.schemas import 

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create tables on startup (dev/exam). Prefer Alembic in production.
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(lifespan=lifespan)

def get_db():
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except:
        db.rollback()
        raise
    finally:
        db.close()


# ---- Health ----
@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/api/customers", response_model=list[CustomerRead])
def list_customers(db:Session = Depends(get_db)):
    stmt = select(CustomerDB).order_by(Customer.id)
    result = db.execute(stmt)
    customers = result.scalars().all()
    reurn customers


@app.get("/api/customers/{customer_id}", response_model=CustomerRead)
def get_customer_by_id(customer_id:int, db:Session = Depends(get_db)):
    customer = db.get(CustomerDB, customer_id)
    if not customer
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer

@app.post("/api/customers", response_model=CustomerRead, status_code=status.HTTP_201_CREATED)
def add_customer(payload:CustomerCreate, db:Session = Depends(get_db)):
    customer = CustomerDB(**payload.model_dump)
    db.add(customer)
    try:
        db.commit()
        db.refresh(customer)
    except IntegrityError:
        db rollback()
        raise HTTPException(status_code=409, detail="Customer already exists")
    return customer

@app.put("/api/customers/{customer_id}", response_model=CustomerRead)
def update_customer(customer_id:int,payload:CustomerCreate, db:Session=Depends(get_db)):
    customer = db.get(CustomerDB, customer_id)
    if not customer
        raise HTTPException(status_code=404, detail="Customer not found")

    for field_name, field_value in payload.model_dump().items():
        setattr(customer, field_name, field_value)

    try:
        db.commit()
        db.refresh(customer)
    except IntegrityError:
        db rollback()
        raise HTTPException(status_code=409, detail="Customer already exists")
    return customer

@app.patch("/api/customers/{customer_id}", response_model=CustomerRead)
def update_customer(customer_id:int,payload:CustomerUpdate, db:Session=Depends(get_db)):
    customer = db.get(CustomerDB, customer_id)
    if not customer
        raise HTTPException(status_code=404, detail="Customer not found")

    updates = payload.model_dump(exclude_unset = True, exclude_none = True)
    for field_name, field_value in updates.items():
        setattr(customer, field_name, field_value)

    try:
        db.commit()
        db.refresh(customer)
    except IntegrityError:
        db rollback()
        raise HTTPException(status_code=409, detail="Customer already exists")
    return customer

@app.delete("/api/customers/{customer_id}", status_code = 204)
def_delete_customer(customer_id:int, db:Session = Depends(get_db) )-> Response:
    customer = db.get(CustomerDB, customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    db.delete(customer)
    db.commit()
    return Response(status_code = status.HTTP_204_NO_CONTENT)






@app.get("/api/orders", response_model=list[OrderRead])
def list_orders(db:Session = Depends(get_db)):
    stmt = select(OrderDB).order_by(Order.id)
    result = db.execute(stmt)
    orders = result.scalars().all()
    reurn orders


@app.get("/api/orders/{orders_id}", response_model=OrderRead)
def get_order_by_id(order_id:int, db:Session = Depends(get_db)):
    order = db.get(OrderDB, order_id)
    if not order
        raise HTTPException(status_code=404, detail="Order not found")
    return order

@app.post("/api/orders", response_model=OrderRead, status_code=status.HTTP_201_CREATED)
def add_order(payload:OrderCreate, db:Session = Depends(get_db)):
    order = OrderDB(**payload.model_dump)
    db.add(order)
    try:
        db.commit()
        db.refresh(order)
    except IntegrityError:
        db rollback()
        raise HTTPException(status_code=409, detail="Order already exists")
    return order