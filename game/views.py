# game/views.py

from rest_framework import generics
from .models import Challenge
from .serializers import ChallengeSerializer

class ChallengeListView(generics.ListAPIView):
    """
    An API view to list all available challenges.
    """
    # This line is the database query. It tells the view to get ALL Challenge objects.
    queryset = Challenge.objects.all()

    # This line tells the view to use the serializer we just created to format the data.
    serializer_class = ChallengeSerializer
class ChallengeDetailView(generics.RetrieveAPIView):
    """
    An API view to retrieve the details of a single challenge.
    """
    queryset = Challenge.objects.all()
    serializer_class = ChallengeSerializer