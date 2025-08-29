# game/models.py

from django.contrib.gis.db import models

class Challenge(models.Model):
    """
    Represents a single challenge or quest in the game.
    """
    title = models.CharField(max_length=200)
    description = models.TextField()
    points = models.IntegerField()
    
    # This is the special geospatial field from PostGIS.
    # It will store the latitude and longitude of the challenge.
    location = models.PointField() 

    # This is a helper method so that challenges are displayed
    # by their title in the Django admin panel.
    def __str__(self):
        return self.title
