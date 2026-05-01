from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager

class User(AbstractUser):
    ROLES = (
        ('patient', 'Patient'),
        ('doctor', 'Doctor')
    )
    role = models.CharField(max_length=10, choices=ROLES)