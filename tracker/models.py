from django.db import models
from django.db import models
from django.contrib.auth.models import User

class StudyRecord(models.Model):
    SUBJECT_CHOICES = [
        ('Maths', 'Maths'),
        ('English', 'English'),
        ('Physics', 'Physics'),
        ('Chemistry', 'Chemistry'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    subject = models.CharField(max_length=20, choices=SUBJECT_CHOICES)
    year = models.IntegerField()
    score = models.FloatField()
    total_questions = models.IntegerField()
    percentage = models.FloatField()
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.subject} {self.year}"



from django.db import models
from django.contrib.auth.models import User

def profile_pic_upload_path(instance, filename):
    return f'profile_pics/user_{instance.user.id}/{filename}'

from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)

    def __str__(self):
        return self.user.username


# This is the Score model
class Score(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    value = models.FloatField()
    date_created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.value}"