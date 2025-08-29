# game/serializers.py

from rest_framework_gis.serializers import GeoFeatureModelSerializer
from .models import Challenge

class ChallengeSerializer(GeoFeatureModelSerializer):
    """
    A serializer for the Challenge model that includes its geographic data.
    """
    class Meta:
        model = Challenge
        # Specifies the fields to include in the JSON output
        fields = ('id', 'title', 'description', 'points')
        # Specifies the field that contains the map data (latitude/longitude)
        geo_field = 'location'