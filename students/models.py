from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=200)
    roll = models.IntegerField(unique=True)
    branch = models.CharField(max_length=100)
    marks = models.IntegerField()
    attendance = models.IntegerField(help_text="Percentage")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
