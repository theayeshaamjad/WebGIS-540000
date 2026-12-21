
from django.contrib.gis import admin
from .models import Facility


@admin.register(Facility)
class FacilityAdmin(admin.GISModelAdmin):
    list_display = ["name", "kind", "added"]
    list_filter = ["kind"]
    search_fields = ["name"]

    # Open the map around NUST, Islamabad
    default_lon = 72.9906
    default_lat = 33.6423
    default_zoom = 12
