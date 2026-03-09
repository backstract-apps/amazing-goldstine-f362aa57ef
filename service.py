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

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_persons(request: Request, db: Session):

    query = db.query(models.Persons)

    persons_all = query.all()
    persons_all = (
        [new_data.to_dict() for new_data in persons_all] if persons_all else persons_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"persons_all": persons_all},
    }
    return res


async def get_persons_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Persons)
    query = query.filter(and_(models.Persons.id == id))

    persons_one = query.first()

    persons_one = (
        (
            persons_one.to_dict()
            if hasattr(persons_one, "to_dict")
            else vars(persons_one)
        )
        if persons_one
        else persons_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"persons_one": persons_one},
    }
    return res


async def post_persons(
    request: Request,
    db: Session,
    raw_data: schemas.PostPersons,
):
    user_id: Union[int, float] = raw_data.user_id
    full_name: str = raw_data.full_name
    age: Union[int, float] = raw_data.age
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "age": age,
        "user_id": user_id,
        "full_name": full_name,
        "created_at_dt": created_at_dt,
    }
    new_persons = models.Persons(**record_to_be_added)
    db.add(new_persons)
    db.commit()
    # db.refresh(new_persons)
    persons_inserted_record = new_persons.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"persons_inserted_record": persons_inserted_record},
    }
    return res


async def put_persons_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPersonsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    full_name: str = raw_data.full_name
    age: Union[int, float] = raw_data.age
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Persons)
    query = query.filter(and_(models.Persons.id == id))
    persons_edited_record = query.first()

    if persons_edited_record:
        for key, value in {
            "id": id,
            "age": age,
            "user_id": user_id,
            "full_name": full_name,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(persons_edited_record, key, value)

        db.commit()

        # db.refresh(persons_edited_record)

        persons_edited_record = (
            persons_edited_record.to_dict()
            if hasattr(persons_edited_record, "to_dict")
            else vars(persons_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"persons_edited_record": persons_edited_record},
    }
    return res


async def delete_persons_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Persons)
    query = query.filter(and_(models.Persons.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        persons_deleted = record_to_delete.to_dict()
    else:
        persons_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"persons_deleted": persons_deleted},
    }
    return res
