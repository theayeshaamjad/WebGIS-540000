# Web GIS Lab 5: A Spatial API — Querying and Collecting Data with GeoDjango

**Submitted to:** Dr. Shahid Nawaz  
**Submitted by:** Ayesha Amjad  
**CMS ID:** 540000  

**Repository Link:** [WebGIS-540000 — Lab 5](https://github.com/theayeshaamjad/WebGIS-540000/tree/main/Lab%205)

---

## Checkpoint 1 — Django Project Setup

![Checkpoint 1: Django setup A](screenshots/CP%201%20a.png)

![Checkpoint 1: Django setup B](screenshots/CP%201%20b.png)

The existing GeoDjango project was configured for the spatial API exercises. The Django environment and project structure were verified before implementing the additional functionality.

## Checkpoint 2 — API and District Data Verification

![Checkpoint 2: API root](screenshots/CP%202%20api%20root.png)

![Checkpoint 2: District API](screenshots/CP%202%20district%201.png)

![Checkpoint 2: JSON response size](screenshots/CP%202%20size%20json.png)

The Django REST Framework API was configured to expose district data through a GeoJSON endpoint. The API root and district responses were accessed successfully through the browser.

## Checkpoint 3 — View-Based District Filtering

![Checkpoint 3: Zoom level 6](screenshots/CP%203%20zoom%206.png)

![Checkpoint 3: Zoom level 9](screenshots/CP%203%20zoom%209.png)

![Checkpoint 3: Zoom level 11](screenshots/CP%203%20zoom%2011.png)

Spatial filtering was implemented to retrieve only the districts visible within the map's current bounding box. This reduces unnecessary data transfer when users view a smaller geographical area.

### Data Transfer Comparison

| Map View | Districts | Response Size | Share of Full Dataset |
|---|---:|---:|---:|
| Full dataset | 160 | 935 kB | 100% |
| Islamabad, zoom 9 | 28 | 139 kB | 14.9% |
| Zoomed out, zoom 6 | 142 | 820 kB | 87.7% |
| Lahore, zoom 11 | 3 | 20.3 kB | 2.2% |

The results demonstrate that bounding-box filtering substantially reduces the response size when users are viewing smaller areas. At a wider zoom level, more districts remain visible, resulting in a larger response.

## Checkpoint 4 — Facility Spatial Model and Django Admin

![Checkpoint 4: Facilities Admin](screenshots/CP4%20Facilities%20Admin.png)

![Checkpoint 4: SQL Geometry](screenshots/CP4%20SQL%20Geometry.png)

A new `Facility` model was created to store point-based facilities in the PostGIS database.

The model includes:

- Facility name
- Facility type (school, health facility, water point or other)
- Date and time of addition
- Point geometry in EPSG:4326

The spatial database table was successfully created through Django migrations. A GiST spatial index was also verified on the geometry column to support efficient spatial queries.

The model was registered in Django Admin, allowing authorized users to add and manage facility records.

## Checkpoint 5 — Spatial API and Data Validation

![Checkpoint 5: Valid POST request](screenshots/CP5%20Valid%20POST.png)

![Checkpoint 5: Invalid facility kind](screenshots/CP5%20Invalid%20Kind.png)

![Checkpoint 5: Invalid sea point](screenshots/CP5%20Invalid%20Sea%20Point.png)

![Checkpoint 5: Reversed coordinates](screenshots/CP5%20Reversed%20Coordinates.png)

A Facility API endpoint was implemented using Django REST Framework and GeoDjango.

The API supports retrieving facility records and submitting new facilities through GeoJSON POST requests.

Server-side validation was implemented to ensure that submitted points fall within Pakistan's district boundaries.

### API Validation Tests

| Test | Result |
|---|---|
| Valid facility POST | Successful facility creation |
| Invalid facility kind | Rejected because the submitted value was not an allowed choice |
| Point in Arabian Sea | HTTP 400 — point was outside Pakistan's districts |
| Reversed coordinates | Rejected because the point did not fall inside a district |

The tests demonstrate the importance of validating both attribute values and geographic coordinates on the server.

## Checkpoint 6 — Interactive Facility Map and Security Testing

![Checkpoint 6: Facility addition form](screenshots/CP6%20Add%20Form.png)

The Leaflet map was extended to display facility locations retrieved from the API.

An interactive facility-addition form was implemented, allowing users to select a location on the map and submit a new facility.

The implementation also included HTML escaping and CSRF protection to improve application security.

### Security and Validation Notes

1. **Geographic validation:** A point selected outside Pakistan was rejected by the server.
2. **Cross-site scripting (XSS):** With HTML escaping enabled, an HTML-based facility name was displayed as text rather than interpreted as executable HTML.
3. **HTML escaping:** Removing the escaping protection can allow malicious HTML to be interpreted by a browser. This illustrates why user-supplied content must be safely escaped before display.
4. **CSRF protection:** The application uses a CSRF token in authenticated POST requests. Removing the required token causes Django's CSRF protection to reject the request.

These tests demonstrate why security checks must be implemented on both the client and server sides.

## Checkpoint 7 — Distance-Based Facility Search (Bonus)

![Checkpoint 7: Facilities within 25 km](screenshots/CP7%2025km%20Search.png)

A distance-based spatial filter was added to the Facility API using `DistanceToPointFilter`.

The map allows users to select a location and search for facilities within a radius of 25 kilometres.

A purple search circle represents the selected search radius, while the API returns facilities located within the specified distance.

**Observed result:** The application successfully identified **11 facilities within 25 km** of the selected location near Islamabad.

This extension demonstrates how spatial distance queries can support location-based facility discovery.

---

## Software Versions

| Software / Package | Verified Version |
|---|---|
| Python | 3.13.9 |
| Django | 6.1.2 |
| Django REST Framework | 3.18.3 |
| Django Filter | 26.2 |
| Django REST Framework GIS | 1.3.0 |
| PostgreSQL | 18 |
| PostGIS | 3.6.0 |

The complete Python environment and package versions are also recorded in `requirements.txt`, generated using `pip freeze`.

---

## Conclusion

Lab 5 successfully extended the existing GeoDjango project into a spatial API for querying and collecting geographic facility data.

The implementation integrated Django REST Framework, PostgreSQL/PostGIS and Leaflet to support GeoJSON-based facility retrieval, spatial filtering, server-side geographic validation and interactive facility collection.

Bounding-box filtering reduced unnecessary data transfer, while distance-based filtering enabled users to identify nearby facilities within a specified radius.

The validation and security tests further demonstrated the importance of server-side geographic checks, HTML escaping and CSRF protection in developing reliable Web GIS applications.

The completed project provides a foundation for developing interactive, database-driven spatial applications that support geographic data collection and location-based analysis.