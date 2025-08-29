# game/admin.py

from django.contrib import admin
from .models import Challenge

# This line tells the admin site to manage the Challenge model.
admin.site.register(Challenge)
