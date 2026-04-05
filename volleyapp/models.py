from django.db import models

class VolleyPlayer(models.Model):
    POSITION_CHOICES = [
        ('setter', 'Setter'),
        ('libero', 'Libero'),
        ('outside', 'Outside Hitter'),
        ('opposite', 'Opposite Hitter'),
        ('middle', 'Middle Blocker'),
    ]

    name = models.CharField(max_length=100)
    dateJoined = models.DateField()
    position = models.CharField(max_length=20, choices=POSITION_CHOICES)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    contactPerson = models.CharField(max_length=100)

    def __str__(self):
        return self.name