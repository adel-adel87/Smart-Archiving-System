"""
auth.py
------------------------------------
User Authentication Module
"""

from dataclasses import dataclass
from typing import Optional


# ==========================================================
# User Model
# ==========================================================

@dataclass
class User:
    username: str
    password: str
    role: str


# ==========================================================
# System Users
# ==========================================================

USERS = {

    "admin": User(
        username="adel123",
        password="123",
        role="manager"
    ),

    "manager": User(
        username="manager123",
        password="0000",
        role="manager"
    ),

    "employee": User(
        username="ali123",
        password="123",
        role="employee"
    )

}


# ==========================================================
# Current Logged User
# ==========================================================

_current_user: Optional[User] = None


# ==========================================================
# Login
# ==========================================================

def login(username: str, password: str):

    global _current_user

    for user in USERS.values():

        if (

            user.username == username

            and

            user.password == password

        ):

            _current_user = user

            return (

                True,

                f"Logged in as {user.role.capitalize()}"

            )

    return (

        False,

        "Incorrect username or password."

    )


# ==========================================================
# Logout
# ==========================================================

def logout():

    global _current_user

    _current_user = None

    return "Logged out successfully."


# ==========================================================
# Current User
# ==========================================================

def current_user():

    return _current_user


# ==========================================================
# Authentication
# ==========================================================

def is_logged_in():

    return _current_user is not None


# ==========================================================
# Authorization
# ==========================================================

def is_manager():

    return (

        _current_user is not None

        and

        _current_user.role == "manager"

    )


def is_employee():

    return (

        _current_user is not None

        and

        _current_user.role == "employee"

    )