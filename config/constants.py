"""
Application Constants
"""


class Role:
    ADMIN = "admin"
    EMPLOYEE = "employee"
    CUSTOMER = "customer"



class Status:
    # NOTE: these values must match the `complaints.status` /
    # `complaint_history.status` ENUM definitions in
    # database/create_tables.py EXACTLY (including spacing),
    # since MySQL ENUM matching is case-insensitive but not
    # whitespace-insensitive.
    SUBMITTED = "Submitted"
    UNDER_REVIEW = "Under Review"
    ASSIGNED = "Assigned"
    IN_PROGRESS = "In Progress"
    RESOLVED = "Resolved"
    CLOSED = "Closed"

    ALL = (
        SUBMITTED,
        UNDER_REVIEW,
        ASSIGNED,
        IN_PROGRESS,
        RESOLVED,
        CLOSED,
    )



class Priority:
    # Must match the `complaints.priority` ENUM in
    # database/create_tables.py.
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"

    ALL = (LOW, MEDIUM, HIGH)



class Rating:
    MIN = 1
    MAX = 5



class Regex:
    """
    Regular expressions used throughout the application.
    """


    NAME = r"^[A-Za-z ]{3,50}$"


    EMAIL = (
        r"^[A-Za-z0-9._%+-]+"
        r"@[A-Za-z0-9.-]+"
        r"\.[A-Za-z]{2,}$"
    )


    PHONE = r"^[6-9]\d{9}$"


    PINCODE = r"^[1-9][0-9]{5}$"


    PASSWORD = (
        r"^(?=.*[a-z])"
        r"(?=.*[A-Z])"
        r"(?=.*\d)"
        r"(?=.*[@$!%*?&])"
        r"[A-Za-z\d@$!%*?&]{8,}$"
    )