# game/urls.py

from django.urls import path
# Import the new view
from .views import ChallengeListView, ChallengeDetailView 

urlpatterns = [
    # The existing path for the LIST of all challenges
    path('', ChallengeListView.as_view(), name='challenge-list'),

    # The NEW path for a SINGLE challenge
    path('<int:pk>/', ChallengeDetailView.as_view(), name='challenge-detail'),
]