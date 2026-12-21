from urllib.request import Request, urlopen
from django.http import HttpResponse
from django.shortcuts import render
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets
from rest_framework_gis.filters import InBBoxFilter
from .models import District
from .serializers import DistrictSerializer


def map_page(request):
    return render(request, "districts/map.html")


def osm_tile(request, z, x, y):
    url = f"https://tile.openstreetmap.org/{z}/{x}/{y}.png"
    req = Request(
        url,
        headers={
            "User-Agent": "NUST-IGIS-WebGIS-Lab5/1.0 (student-local-dev)"
        },
    )
    with urlopen(req, timeout=10) as resp:
        data = resp.read()
        content_type = resp.headers.get("Content-Type", "image/png")
    return HttpResponse(data, content_type=content_type)


class DistrictViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = District.objects.all()
    serializer_class = DistrictSerializer
    # ?in_bbox=west,south,east,north and ?province=Sindh
    filter_backends = [InBBoxFilter, DjangoFilterBackend]
    bbox_filter_field = "geom"
    bbox_filter_include_overlapping = True
    filterset_fields = ["province"]