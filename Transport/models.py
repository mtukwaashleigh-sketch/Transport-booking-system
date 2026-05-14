from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

# Status choices defined once
STATUS_CHOICES = [
    ("Pending", "Pending"),
    ("Approved", "Approved"),
    ("Completed", "Completed"),
    ("Rejected", "Rejected"),
]

class Vehicle(models.Model):
    plate_number = models.CharField(max_length=20, unique=True)
    capacity = models.IntegerField()
    status = models.CharField(max_length=20, default="Available")

    def __str__(self):
        return self.plate_number


class Driver(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    license_number = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Booking(models.Model):
    requester = models.ForeignKey(User, on_delete=models.CASCADE)
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE)
    driver = models.ForeignKey(Driver, on_delete=models.SET_NULL, null=True, blank=True)
    date = models.DateField()
    purpose = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Pending"
    )

    def clean(self):
        # Prevent double booking of the same vehicle on the same date
        conflict = Booking.objects.filter(
            vehicle=self.vehicle,
            date=self.date,
            status="Approved"
        ).exclude(id=self.id)

        if conflict.exists():
            raise ValidationError("This vehicle is already booked for that date.")

    def __str__(self):
        return f"{self.vehicle.plate_number} - {self.date} ({self.status})"
