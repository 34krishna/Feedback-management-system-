from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings


class User(AbstractUser):
    email = models.EmailField(unique=True)
    date_of_birth = models.DateField(null=True, blank=True)
    image = models.ImageField(upload_to="uploads/", default="a.png")

    def __str__(self):
        return self.username
    
class TeamMember(models.Model):
    email = models.EmailField(unique=True)  
    name = models.CharField(max_length=100)
    lname = models.CharField(max_length=50)
    user_type = models.CharField(max_length=50)
    password = models.CharField(max_length=128, blank=True, null=True)

    status = models.CharField(max_length=20, choices=[('active', 'Active'), ('inactive', 'Inactive')], default='Inactive')

    def __str__(self):
        return f'({self.name}) ({self.lname}) ({self.user_type})'


class Business(models.Model):
    name = models.CharField(max_length=100)
    logo = models.ImageField(upload_to='business_logos/', default='default_logo.png')

    def __str__(self):
        return self.name
    

class FeedbackForm(models.Model):
    form_name = models.CharField(max_length=100)
    business = models.ForeignKey(Business, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, default='active')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.form_name} ({self.business.name})"

class FeedbackQuestion(models.Model):
    QUESTION_TYPES = [
        ('text', 'Text'),
        ('rating', 'Rating'),
    ]
    form = models.ForeignKey(FeedbackForm, on_delete=models.CASCADE, related_name='questions')
    question_text = models.CharField(max_length=255)
    question_type = models.CharField(max_length=10, choices=QUESTION_TYPES, default='text') 

    def __str__(self):
        return f"{self.form.form_name} - {self.question_text}"

class FeedbackResponse(models.Model):
    form = models.ForeignKey(FeedbackForm, on_delete=models.CASCADE, related_name='responses')
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15, blank=True, null=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Response by {self.name} for {self.form.form_name}"


class Answer(models.Model):
    response = models.ForeignKey(FeedbackResponse, on_delete=models.CASCADE, related_name='answers')
    question = models.ForeignKey(FeedbackQuestion, on_delete=models.CASCADE)
    answer_text = models.TextField()  
    def __str__(self):
        return f"{self.question.question_text} -> {self.answer_text}"