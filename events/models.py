import uuid
from django.db import models
from django.contrib.auth.models import User


class Event(models.Model):
    CATEGORY_CHOICES = [
        ('HACKATHON', 'Hackathon'),
        ('WORKSHOP', 'Workshop'),
        ('CONTEST', 'Coding Contest'),
    ]
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='HACKATHON')
    event_date = models.DateTimeField()
    venue = models.CharField(max_length=150)
    max_team_size = models.PositiveIntegerField(default=4)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_events')

    def __str__(self):
        return self.title


class Team(models.Model):
    team_name = models.CharField(max_length=100)
    invite_code = models.CharField(max_length=8, unique=True, blank=True)
    leader = models.ForeignKey(User, on_delete=models.CASCADE, related_name='led_teams')
    members = models.ManyToManyField(User, related_name='teams', blank=True)
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='teams')

    def save(self, *args, **kwargs):
        if not self.invite_code:
            self.invite_code = uuid.uuid4().hex[:8].upper()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.team_name} ({self.event.title})"


class Registration(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('APPROVED', 'Approved'),
    ]
    team = models.OneToOneField(Team, on_delete=models.CASCADE)
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='registrations')
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='APPROVED')
    score = models.IntegerField(default=0)
    registered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.team.team_name} - Score: {self.score}"