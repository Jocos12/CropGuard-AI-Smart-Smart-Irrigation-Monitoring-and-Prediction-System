from django.db import models

# 
class Device(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    device_token = models.CharField(max_length=255, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    

# SensorReading model
class SensorReading(models.Model):

    device = models.ForeignKey(
        Device,
        on_delete=models.CASCADE,
        related_name="readings"
    )

    temperature = models.FloatField()

    humidity = models.FloatField()

    soil_moisture = models.FloatField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.device.name} - {self.created_at}"