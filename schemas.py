from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    id: uuid.UUID
    created_at: datetime.time
    email: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[bool]=None


class ReadUsers(BaseModel):
    id: uuid.UUID
    created_at: datetime.time
    email: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[bool]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    created_at: Any = Field(...)
    email: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[bool]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Any = Field(...)
    created_at: Any = Field(...)
    email: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[bool]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
