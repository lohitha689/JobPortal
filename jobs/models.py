from django.db import models
from django.conf import settings

class Job(models.Model):

    JOB_TYPES = (
        ('fulltime', 'Full Time'),
        ('parttime', 'Part Time'),
        ('internship', 'Internship'),
    )

    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200)

    description = models.TextField()

    location = models.CharField(max_length=100)

    salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    job_type = models.CharField(
        max_length=20,
        choices=JOB_TYPES
    )

    recruiter = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='posted_jobs'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
