from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
from django.core.exceptions import ValidationError

# Create your models here.
name_validator = RegexValidator(regex='^[a-zA-Z\s]+$', message='Name must contain only alphabetic characters.')

def validateEmail(value):
    allowed_domains = ['esprit.tn', 'univ.tn','mit.edu']
    domain = value.split('@')[-1]
    if domain not in allowed_domains:
        raise ValidationError(f'Email domain must be one of the following: {", ".join(allowed_domains)}')   

class User(AbstractUser):
    ROLE_CHOICES = [
        ("participant", "Participant"),
        ("committee", "Organizing Committee"),
        ("membre", "Membre"),
    ]
    user_id=models.CharField(max_length=20, unique=True,primary_key=True)
    first_name=models.CharField(max_length=30,validators=[name_validator])
    last_name=models.CharField(max_length=30,validators=[name_validator])
    email=models.EmailField(unique=True)
    role=models.CharField(max_length=20, choices=ROLE_CHOICES)
    nationality=models.CharField(max_length=30)

    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)