# task/models.py
from django.db import models

class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    Catagory = models.ForeignKey('Catagory', on_delete=models.CASCADE, related_name='tasks', null=True, blank=True)
    priority = models.ForeignKey('Priority', on_delete=models.CASCADE, related_name='tasks', null=True, blank=True)

    def __str__(self):
        return self.title
    
class Catagory(models.Model):
    name = models.CharField(max_length=100)
    CREATED_AT = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.name
class Priority(models.Model):
    choice = models.TextChoices('choice', 'Low Medium High')
    level = models.CharField(max_length=50, choices=choice.choices, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.level or ""
