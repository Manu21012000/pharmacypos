from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """
    Custom user model to allow future extension if needed.
    Roles are handled via Django Groups: Admin, Manager, Cashier.
    """

    def __str__(self) -> str:
        return self.get_full_name() or self.username
