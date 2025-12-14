from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Survey(models.Model):
    title = models.CharField(max_length=200)

    def __str__(self):
        return self.title

class Section(models.Model):
    survey = models.ForeignKey(Survey, related_name='sections', on_delete=models.CASCADE)
    section_title = models.CharField(max_length=200)

    def __str__(self):
        return self.section_title

class Question(models.Model):
    section = models.ForeignKey(Section, related_name='questions', on_delete=models.CASCADE)
    question_text = models.CharField(max_length=200)
    has_others_option = models.BooleanField(default=False)  # Add this field to indicate "Others" option

    def __str__(self):
        return self.question_text

class Choice(models.Model):
    question = models.ForeignKey(Question, related_name='choices', on_delete=models.CASCADE)
    choice_text = models.CharField(max_length=200)

    def __str__(self):
        return self.choice_text

class Response(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    choice = models.ForeignKey(Choice, null=True, on_delete=models.CASCADE)
    respondent = models.ForeignKey(User, on_delete=models.CASCADE)
    other_text = models.CharField(max_length=255, null=True, blank=True)
    
    
    class Meta:
        unique_together = ('respondent', 'question')

    def __str__(self):
            return f"{self.respondent.username} - {self.question.question_text } - {self.other_text if self.other_text else self.choice.choice_text}"

class Comment(models.Model):
    respondent = models.ForeignKey(User, on_delete=models.CASCADE)
    additional_comment = models.TextField(null=True, blank=True)
    
    def __str__(self):
        return f"{self.respondent.username} - {self.additional_comment}"
    
class Feedback(models.Model):
    respondent = models.ForeignKey(User, on_delete=models.CASCADE)
    feedback = models.TextField(null=True)
    
    def __str__(self):
        return f"{self.respondent.username} - {self.feedback}"
    