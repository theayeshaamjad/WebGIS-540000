
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets
from rest_framework_gis.filters import DistanceToPointFilter, InBBoxFilter

from .models import Facility
from .serializers import FacilitySerializer


class FacilityViewSet(viewsets.ModelViewSet):
    queryset = Facility.objects.all()
    serializer_class = FacilitySerializer

    # Allow reading and adding facilities only.
    # Updating and deleting remain disabled.
    http_method_names = ["get", "post", "head", "options"]

    # Enable bounding-box, distance and facility-kind filtering.
    filter_backends = [
        InBBoxFilter,
        DistanceToPointFilter,
        DjangoFilterBackend
    ]

    bbox_filter_field = "geom"

    distance_filter_field = "geom"
    distance_filter_convert_meters = True

    filterset_fields = ["kind"]
