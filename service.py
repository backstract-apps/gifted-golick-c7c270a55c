from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    Users_all = query.all()
    Users_all = (
        [new_data.to_dict() for new_data in Users_all] if Users_all else Users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"Users_all": Users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    Users_one = query.first()

    Users_one = (
        (Users_one.to_dict() if hasattr(Users_one, "to_dict") else vars(Users_one))
        if Users_one
        else Users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"Users_one": Users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    created_at: datetime.datetime = raw_data.created_at
    email: str = raw_data.email
    full_name: str = raw_data.full_name
    role: str = raw_data.role
    is_active: bool = raw_data.is_active

    record_to_be_added = {
        "role": role,
        "email": email,
        "full_name": full_name,
        "is_active": is_active,
        "created_at": created_at,
    }
    new_Users = models.Users(**record_to_be_added)
    db.add(new_Users)
    db.commit()
    db.refresh(new_Users)
    Users_inserted_record = new_Users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"Users_inserted_record": Users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: uuid.UUID = raw_data.id
    created_at: datetime.datetime = raw_data.created_at
    email: str = raw_data.email
    full_name: str = raw_data.full_name
    role: str = raw_data.role
    is_active: bool = raw_data.is_active

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    Users_edited_record = query.first()

    if Users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "full_name": full_name,
            "is_active": is_active,
            "created_at": created_at,
        }.items():
            setattr(Users_edited_record, key, value)

        db.commit()

        db.refresh(Users_edited_record)

        Users_edited_record = (
            Users_edited_record.to_dict()
            if hasattr(Users_edited_record, "to_dict")
            else vars(Users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"Users_edited_record": Users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        Users_deleted = record_to_delete.to_dict()
    else:
        Users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"Users_deleted": Users_deleted},
    }
    return res
