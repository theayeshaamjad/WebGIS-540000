from django.contrib.gis.geos import MultiPolygon, Polygon
from django.test import TestCase
from rest_framework.test import APIClient

from districts.models import District
from .models import Facility


class FacilityApiTests(TestCase):
    def setUp(self):
        square = Polygon(((72, 32), (74, 32), (74, 35), (72, 35), (72, 32)))
        District.objects.create(
            name="Islamabad",
            province="Islamabad",
            pcode="PK-ICT",
            area_km2=906,
            geom=MultiPolygon(square, srid=4326),
        )
        self.client = APIClient()

    def test_valid_post_returns_created(self):
        response = self.client.post(
            "/api/facilities/",
            {
                "name": "IGIS, NUST",
                "kind": "school",
                "geom": {"type": "Point", "coordinates": [72.9906, 33.6423]},
            },
            format="json",
        )
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data["properties"]["district"], "Islamabad")

    def test_point_outside_pakistan_is_rejected(self):
        response = self.client.post(
            "/api/facilities/",
            {
                "name": "Sea point",
                "kind": "other",
                "geom": {"type": "Point", "coordinates": [64.0, 23.0]},
            },
            format="json",
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("not inside any district", str(response.data))

    def test_invalid_kind_is_rejected(self):
        response = self.client.post(
            "/api/facilities/",
            {
                "name": "Invalid kind",
                "kind": "castle",
                "geom": {"type": "Point", "coordinates": [72.9906, 33.6423]},
            },
            format="json",
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("not a valid choice", str(response.data))

    def test_reversed_coordinates_are_rejected(self):
        response = self.client.post(
            "/api/facilities/",
            {
                "name": "Reversed coordinates",
                "kind": "other",
                "geom": {"type": "Point", "coordinates": [33.6423, 72.9906]},
            },
            format="json",
        )
        self.assertEqual(response.status_code, 400)

    def test_distance_filter_excludes_out_of_radius_facility(self):
        Facility.objects.create(
            name="Nearby",
            kind="other",
            geom="SRID=4326;POINT(72.9906 33.6423)",
        )
        Facility.objects.create(
            name="Far",
            kind="other",
            geom="SRID=4326;POINT(67.0011 24.8607)",
        )
        response = self.client.get(
            "/api/facilities/",
            {"dist": "25000", "point": "72.9906,33.6423"},
        )
        self.assertEqual(response.status_code, 200)
        names = [
            feature["properties"]["name"]
            for feature in response.json()["features"]
        ]
        self.assertIn("Nearby", names)
        self.assertNotIn("Far", names)
