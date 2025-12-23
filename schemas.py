from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    id: str
    email: Optional[str]=None
    password_hash: Optional[str]=None
    lat: Optional[float]=None
    lon: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    id: str
    email: Optional[str]=None
    password_hash: Optional[str]=None
    lat: Optional[float]=None
    lon: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Interests(BaseModel):
    id: str
    name: Optional[str]=None
    category: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadInterests(BaseModel):
    id: str
    name: Optional[str]=None
    category: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserInterests(BaseModel):
    user_id: str
    interest_id: str


class ReadUserInterests(BaseModel):
    user_id: str
    interest_id: str
    class Config:
        from_attributes = True


class Matches(BaseModel):
    id: str
    user1_id: Optional[str]=None
    user2_id: Optional[str]=None
    status: Optional[str]=None
    match_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadMatches(BaseModel):
    id: str
    user1_id: Optional[str]=None
    user2_id: Optional[str]=None
    status: Optional[str]=None
    match_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Messages(BaseModel):
    id: str
    match_id: Optional[str]=None
    sender_id: Optional[str]=None
    content: Optional[str]=None
    is_read: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadMessages(BaseModel):
    id: str
    match_id: Optional[str]=None
    sender_id: Optional[str]=None
    content: Optional[str]=None
    is_read: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostMatches(BaseModel):
    id: str = Field(..., max_length=100)
    user1_id: Optional[str]=None
    user2_id: Optional[str]=None
    status: Optional[str]=None
    match_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMatchesId(BaseModel):
    id: str = Field(..., max_length=100)
    user1_id: Optional[str]=None
    user2_id: Optional[str]=None
    status: Optional[str]=None
    match_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserInterests(BaseModel):
    user_id: str = Field(..., max_length=100)
    interest_id: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutInterestsId(BaseModel):
    id: str = Field(..., max_length=100)
    name: Optional[str]=None
    category: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    id: str = Field(..., max_length=100)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    lat: Optional[Any]=None
    lon: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserInterestsUserId(BaseModel):
    user_id: str = Field(..., max_length=100)
    interest_id: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutMessagesId(BaseModel):
    id: str = Field(..., max_length=100)
    match_id: Optional[str]=None
    sender_id: Optional[str]=None
    content: Optional[str]=None
    is_read: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    lat: Optional[Any]=None
    lon: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMessages(BaseModel):
    id: str = Field(..., max_length=100)
    match_id: Optional[str]=None
    sender_id: Optional[str]=None
    content: Optional[str]=None
    is_read: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostInterests(BaseModel):
    id: str = Field(..., max_length=100)
    name: Optional[str]=None
    category: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetMatchesIdQueryParams(BaseModel):
    """Query parameter validation for get_matches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserInterestsUserIdQueryParams(BaseModel):
    """Query parameter validation for get_user_interests_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteUserInterestsUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_interests_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteInterestsIdQueryParams(BaseModel):
    """Query parameter validation for delete_interests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMatchesIdQueryParams(BaseModel):
    """Query parameter validation for delete_matches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMessagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetInterestsIdQueryParams(BaseModel):
    """Query parameter validation for get_interests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMessagesIdQueryParams(BaseModel):
    """Query parameter validation for get_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
