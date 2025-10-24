from django.db import models

# Create your models here.
from django.db import models

class LearningJourney(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateField(auto_now_add=True)

    def str(self):
        return self.title

class AboutMe(models.Model):
    name = models.CharField(max_length=100, default="Sonam Wangmo")
    email = models.EmailField()
    bio = models.TextField()
    hobbies = models.TextField(blank=True)

    def str(self):
        return self.name