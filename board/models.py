from django.db import models

# Create your models here.
class Task(models.Model):
  class Status(models.TextChoices):
    PLANNING = "planning", "Planning"
    PROGRESS = "progress", "Progress"
    COMPLETED = "completed", "Completed"

  title = models.CharField(max_length=200)
  status = models.CharField(max_length=20, choices=Status.choices, default=Status.PLANNING)
  created_at = models.DateTimeField(auto_now_add=True)

  def __str__(self):
    return self.title