from django.db import models



# http://127.0.0.1:8000/api/restaurants/       (To run the browser to add server)

# Create your models here.
class Restaurant(models.Model):
    name=models.CharField(max_length=100)
    location=models.CharField(max_length=100)
    address=models.CharField(max_length=100)
    def __str__(self):
        return self.name
  