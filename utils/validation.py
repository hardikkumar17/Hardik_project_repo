import re

from config.constants import Regex


class Validation:
    """
    Contains all validation methods used in the application.

    All patterns are defined once in config.constants.Regex and
    reused here, so there is a single source of truth for what
    counts as a valid name/email/phone/password.
    """



    @staticmethod
    def is_empty(value):
        """
        Checks whether a value is empty.
        """

        if value is None:
            return True


        if str(value).strip() == "":
            return True


        return False



    @staticmethod
    def is_valid_email(email):
        """
        Validates email format.
        """

        if Validation.is_empty(email):
            return False


        return re.match(
            Regex.EMAIL,
            email
        ) is not None



    @staticmethod
    def is_valid_phone(phone):
        """
        Validates phone number (10 digits, Indian mobile format).
        """

        if Validation.is_empty(phone):
            return False


        return re.match(
            Regex.PHONE,
            phone
        ) is not None



    @staticmethod
    def is_valid_password(password):
        """
        Checks password strength.

        Requires at least 8 characters, including an uppercase
        letter, a lowercase letter, a digit and a special
        character from @$!%*?&
        """

        if password is None:
            return False


        return re.match(
            Regex.PASSWORD,
            password
        ) is not None



    @staticmethod
    def is_valid_name(name):
        """
        Validates person name (3-50 letters/spaces).
        """

        if Validation.is_empty(name):
            return False


        return re.match(
            Regex.NAME,
            name
        ) is not None
