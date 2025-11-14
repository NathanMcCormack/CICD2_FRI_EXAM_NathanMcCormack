from typing import Annotated, Optional, List
from pydantic import BaseModel, EmailStr, Field, StringConstraints, ConfigDict

from annotated types import Ge, Le

NameStr = Annotated[str, StringConstraints(min_length = 1, max_length= 100)]
CustomerSinceInt = Annotated[int, Ge(2000), Le(2100)]
OrderNumberStr = Annotated[str, StringConstraints(min_length = 1, max_length= 100)]
TotalcentsInt = Annotated[int, Ge(1), Le(1000000)]

class CustomerCreate(BaseModel):
    name: NameStr
    email: EmailStr
    customer_since: CustomerSinceInt

class CustomerRead(BaseModel):
    model_config = ConfigDict(from_attributes=true)
    id: int
    name: NameStr
    email: EmailStr
    customer_since: CustomerSinceInt

class CustomerUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    customer_since: Optional[int] = None


class OrderRead(BaseModel):
    model_config = ConfigDict(from_attributes=true)
    id: int 
    order_number: OrderNumberStr
    total_cents: TotalcentsInt
    customer_id: int

class OrderCreate(BaseModel):
    order_number: OrderNumberStr
    total_cents: TotalcentsInt
    customer_id: int
