from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Profile(models.Model):
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Prefer not to say', 'Prefer not to say'),
        ('Other', 'Other'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100, null=True, blank=True)
    phone_number = models.CharField(max_length=100, null=True, blank=True)
    gender = models.CharField(max_length=100, choices=GENDER_CHOICES, null=True, blank=True)
    other_gender = models.CharField(max_length=100, null=True, blank=True)
    

    def __str__(self):
        # return self.user.username
        return f"{self.user.username} - {self.other_gender if self.other_gender else self.gender}"
    
    
    def save(self, *args, **kwargs):
        super(Profile, self).save(*args, **kwargs)
