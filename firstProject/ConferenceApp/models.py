from django.db import models
from UserApp.models import User
from django.core.validators import MinLengthValidator , MaxLengthValidator
from django.core.validators import FileExtensionValidator as FileExtentionValiidator
from django.core.exceptions import ValidationError

# Create your models here.
class Conference(models.Model):

    THEME_CHOICE=[
        ("AI","Artificial Intelligence"),
        ("Web Development","Web Development"),
        ("Data Science","Data Science"),
        ("Cybersecurity","Cybersecurity"),
        ("Cloud Computing","Cloud Computing"),
    ]
    name=models.CharField(max_length=200,validators=[MinLengthValidator(5,"Name must be at least 5 characters long")])
    theme=models.CharField(max_length=200,choices=THEME_CHOICE)
    location=models.CharField(max_length=200)
    start_date=models.DateField()
    end_date=models.DateField()
    description=models.TextField(validators=[MinLengthValidator(20,"Description must be at least 20 characters long"),MaxLengthValidator(300,"Description cannot exceed 300 characters")])

    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name

    
    def clean(self):
        if self.end_date and self.start_date:
            if self.end_date < self.start_date:
                raise ValidationError("End date must be after start date.")
        

class Organizing_committee(models.Model):
    conference=models.ForeignKey(Conference, on_delete=models.CASCADE)
    user=models.ForeignKey(User, on_delete=models.CASCADE)
    commitee_role=models.CharField(max_length=100)
    date_joined=models.CharField(max_length=100)

class Sunbmissions(models.Model):
    ROLE_CHOICES = [
        ("pending", "Pending"), 
        ("accepted", "Accepted"), 
        ("rejected", "Rejected"),
    ]
    conference=models.ForeignKey(Conference, on_delete=models.CASCADE)
    user=models.ForeignKey(User, on_delete=models.CASCADE)
    title=models.CharField(max_length=200)
    abstract=models.TextField()
    keywords=models.CharField(max_length=200)
    paper=models.FileField(upload_to='submissions/',validators=[FileExtentionValiidator(allowed_extensions=['pdf'])])
    status=models.CharField(max_length=100, default='pending', choices=ROLE_CHOICES)
    Sunbmissions_date=models.DateTimeField(auto_now_add=True)
    payed=models.BooleanField(default=False)
    