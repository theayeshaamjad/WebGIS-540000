# Web GIS Laboratory 5
## A Spatial API: Querying and Collecting Data with GeoDjango

**Student:** Ayesha Amjad  
**Programme:** MS Remote Sensing and GIS  
**Institute:** Institute of Geographical Information Systems (IGIS), NUST  
**Instructor:** Dr. Shahid Nawaz Khan

---

## 1. Introduction and Objectives

The objective of this laboratory was to develop a read-and-write spatial API using GeoDjango, Django REST Framework (DRF), and PostGIS. The work extended the previous Lab 4 project by introducing API-based access to district data, spatial and attribute filtering, a facility model, server-side validation, and an interactive Leaflet map.

The main objectives were to:

- Create a GeoJSON API for district data.
- Retrieve districts within the current map extent.
- Measure data-transfer reduction at different map scales.
- Create and manage facility point features using GeoDjango.
- Validate incoming facility locations using PostGIS.
- Add facilities through an interactive Leaflet interface.
- Implement CSRF protection and safe display of user-entered text.
- Search for facilities within a 25 km distance.

## 2. Checkpoint 1 — Project Setup and Environment

The Lab 5 project was created from the existing Lab 4 project, retaining the PostgreSQL/PostGIS database and district dataset. A separate Python virtual environment was configured, and the required API libraries were installed.

The database contained **160 district records**.

| Package | Version |
|---|---:|
| Django | 6.1.2 |
| Django REST Framework | 3.18.3 |
| djangorestframework-gis | 1.3.0 |
| django-filter | 26.2 |
| psycopg | 3.3.6 |
| psycopg-binary | 3.3.6 |
| asgiref | 3.13.0 |
| sqlparse | 0.6.0 |
| tzdata | 2026.5 |
| pypdf | 7.2.0 |

**Additional environment details:** Python 3.13.9, PostgreSQL 18, PostGIS 3.6.0, and GDAL 3.13.3.

The Django project check completed successfully:

`System check identified no issues (0 silenced).`

### Figure 1.1 — Python Environment and Installed Packages

![Figure 1.1 — Python Environment and Installed Packages](<screenshots/CP 1 a.png>)

### Figure 1.2 — District Database Count and Project Setup

![Figure 1.2 — District Database Count and Project Setup](<screenshots/CP 1 b.png>)

## 3. Checkpoint 2 — First Spatial API

Django REST Framework and its GIS extension were enabled in the project. A `DistrictSerializer` was created using `GeoFeatureModelSerializer` to convert district records into GeoJSON features.

A read-only `DistrictViewSet` was implemented and registered through a DRF router. This provided API endpoints for the district collection and individual district records.

The API was tested through the following endpoints:

- `/api/` — displays the available API endpoints.
- `/api/districts/` — returns the district GeoJSON FeatureCollection.
- `/api/districts/ID/` — returns an individual district.
- `/api/districts/?format=json` — returns the district data in JSON format.

The API successfully exposed all **160 districts** from the database.

### Figure 2.1 — Django REST Framework API Root

![Figure 2.1 — Django REST Framework API Root](<screenshots/CP 2 api root.png>)

### Figure 2.2 — Individual District in the Browsable API

![Figure 2.2 — Individual District in the Browsable API](<screenshots/CP 2 district 1.png>)

### Figure 2.3 — District JSON Response and Network Size

![Figure 2.3 — District JSON Response and Network Size](<screenshots/CP 2 size json.png>)

## 4. Checkpoint 3 — Spatial Filtering and Loading Data by Map View

Spatial and attribute filtering were added to the district API using `InBBoxFilter` and `DjangoFilterBackend`.

Two types of filtering were implemented:

- **Bounding-box filtering:** retrieves districts intersecting the visible map extent through the `in_bbox` parameter.
- **Attribute filtering:** retrieves districts based on their province through the `province` parameter.

Example requests:

- `/api/districts/?province=Sindh`
- `/api/districts/?in_bbox=74.0,31.2,74.7,31.8`

The Leaflet map was modified to request only the districts within its current visible extent. The `moveend` event triggers a new request after panning or zooming. An `AbortController` cancels an unfinished previous request to prevent outdated results from replacing the latest map view.

### 4.1 Measurement Results

The response size and number of districts were recorded at different map scales using the browser Network tab.

| Map view | Districts returned | Response size |
|---|---:|---:|
| Complete dataset | 160 | 935 KB |
| Islamabad at zoom level 9 | 28 | 139 KB |
| Zoomed out at zoom level 6 | 142 | 820 KB |
| Lahore at zoom level 11 | 3 | 20.3 KB |

### 4.2 Interpretation

The results demonstrate that loading data by map extent reduces unnecessary data transfer, particularly when viewing a smaller geographic area.

At zoom level 9, only 28 of the 160 districts were returned, reducing the response from 935 KB to 139 KB. At zoom level 11, only 3 districts were returned, requiring 20.3 KB.

At zoom level 6, however, 142 districts were visible, so the reduction was relatively small compared with the complete dataset because the map displayed a much larger geographic area.

### Figure 3.1 — Districts at Zoom Level 6

![Figure 3.1 — Districts at Zoom Level 6](<screenshots/CP 3 zoom 6.png>)

### Figure 3.2 — Districts at Zoom Level 9

![Figure 3.2 — Districts at Zoom Level 9](<screenshots/CP 3 zoom 9.png>)

### Figure 3.3 — Districts at Zoom Level 11

![Figure 3.3 — Districts at Zoom Level 11](<screenshots/CP 3 zoom 11.png>)

## 5. Checkpoint 4 — Facility Model and Django Admin

A new Django application named `facilities` was created to store point-based facility information.

The `Facility` model contains the following fields:

- `name` — name of the facility.
- `kind` — facility category.
- `added` — automatically recorded creation date and time.
- `geom` — geographic point geometry with SRID 4326.

Four facility categories were defined: school, health, water, and other.

The model was registered in Django Admin using `GISModelAdmin`, allowing facilities to be added and positioned interactively on a map.

The database migration generated a spatial geometry column and a spatial index for the facility geometry. The migration was applied successfully, and facilities were added through the administration interface.

### Figure 4.1 — Facility Records in Django Admin

![Figure 4.1 — Facility Records in Django Admin](<screenshots/CP4 Facilities Admin.png>)

### Figure 4.2 — Facility Geometry and Spatial Index in SQL

![Figure 4.2 — Facility Geometry and Spatial Index in SQL](<screenshots/CP4 SQL Geometry.png>)

## 6. Checkpoint 5 — Spatial API and Server-Side Validation

A `FacilitySerializer` was developed using `GeoFeatureModelSerializer` to exchange facility information in GeoJSON format.

A spatial lookup was implemented to determine the district containing each facility. The district is calculated dynamically through the PostGIS spatial lookup `geom__contains`, rather than being stored as a separate field.

Server-side geometry validation was also implemented. A point is accepted only if it falls within a district of Pakistan.

The facility API was registered at:

`/api/facilities/`

A valid GeoJSON POST request was tested using the NUST location:

- **Name:** IGIS, NUST
- **Kind:** school
- **Coordinates:** `[72.9906, 33.6423]`

The API returned **HTTP 201 Created**, and the response identified the district as Islamabad.

### 6.1 Validation Tests

Three invalid submissions were tested:

| Test | Input | Result |
|---|---|---|
| Point in the sea | `[64.0, 23.0]` | Rejected because the point is outside Pakistan's districts. |
| Invalid facility category | `kind: "castle"` | Rejected because the category is not among the permitted choices. |
| Reversed coordinates | `[33.6423, 72.9906]` | Rejected because the resulting point does not fall inside a district. |

The geometry validation error for points outside all districts was:

`This point is not inside any district of Pakistan.`

These tests demonstrate that the server validates incoming data before saving it to the database.

### Figure 5.1 — Successful Facility POST Request

![Figure 5.1 — Successful Facility POST Request](<screenshots/CP5 Valid POST.png>)

### Figure 5.2 — Invalid Facility Category

![Figure 5.2 — Invalid Facility Category](<screenshots/CP5 Invalid Kind.png>)

### Figure 5.3 — Point Outside Pakistan

![Figure 5.3 — Point Outside Pakistan](<screenshots/CP5 Invalid Sea Point.png>)

### Figure 5.4 — Reversed Coordinate Order

![Figure 5.4 — Reversed Coordinate Order](<screenshots/CP5 Reversed Coordinates.png>)

## 7. Checkpoint 6 — Interactive Facility Collection Using Leaflet

The Leaflet map was extended to display facility points retrieved from the facility API and allow users to add new facilities by clicking on the map.

The interface provides three modes:

- **Look:** displays district boundaries and existing facilities.
- **Add a facility:** opens a form to enter a facility name and category at the clicked location.
- **Find within 25 km:** provides the distance-search functionality implemented in Part 7.

The add form sends a GeoJSON POST request to the facility API. Coordinates are sent in GeoJSON order, `[longitude, latitude]`, and rounded to five decimal places.

### 7.1 Security and Validation Tests

The following tests were performed:

1. **Adding a facility in the Arabian Sea:** the server-side spatial validation rejects the point because it does not fall within any district of Pakistan.

2. **Displaying a name containing HTML:** a facility name containing `<img src=x onerror=alert(1)>` is displayed as text when `escapeHtml()` is applied.

3. **Testing without HTML escaping:** removing `escapeHtml()` allows the browser to interpret the user-entered value as HTML, demonstrating a cross-site scripting (XSS) vulnerability. The escaping function was restored after the test.

4. **Testing CSRF protection:** after logging in to Django Admin in the same browser, the map submission works when the `X-CSRFToken` header is included. Removing this header causes the authenticated POST request to fail CSRF validation. The header was restored.

The map also uses `.textContent` to display error messages safely and `bubblingMouseEvents: false` to prevent clicks on facility markers from triggering the map's add-facility click handler.

### Figure 6.1 — Interactive Facility Addition Form

![Figure 6.1 — Interactive Facility Addition Form](<screenshots/CP6 Add Form.png>)

## 8. Checkpoint 7 — Finding Facilities Within 25 km

The distance-filtering extension was implemented using `DistanceToPointFilter` in the facility viewset.

The API uses the following request:

`/api/facilities/?dist=25000&point=72.9906,33.6423`

The distance is specified in metres, and `distance_filter_convert_meters = True` ensures that the search uses metres rather than geographic degrees.

The Leaflet map was also updated so that selecting **Find within 25 km** and clicking a location draws a 25 km radius and displays the facilities returned by the API.

The test around NUST returned **11 facilities within 25 km**. The map displayed the search radius and listed the matching facility names.

### Figure 7.1 — Facility Search Within 25 km of NUST

![Figure 7.1 — Facility Search Within 25 km of NUST](<screenshots/CP7 25km Search.png>)

## 9. Answers to Laboratory Questions

### Question 1

**From your Part 3 table: why does loading by view save so much at zoom 9 and so little at zoom 6? What would help at the scale of the whole country?**

At zoom level 9, the map displays a relatively small area around Islamabad, so only 28 of the 160 districts are requested. This reduces the response size from 935 KB to 139 KB. At zoom level 6, a much larger area is visible and 142 districts are returned, so the reduction is much smaller.

At the scale of the whole country, vector tiles or generalized datasets would help. They provide simplified geographic features at smaller scales and avoid repeatedly transferring detailed geometries that are not necessary for a country-wide view.

### Question 2

**The facility’s district is worked out each time it is sent, instead of being stored. Give one advantage and one cost.**

The main advantage is that the district information remains accurate if district boundaries change because the spatial relationship is calculated dynamically using PostGIS. It also avoids storing duplicate district information in the facility table.

The cost is additional spatial-query processing whenever facility data is retrieved, which may increase response time when many facilities are requested.

### Question 3

**The map already stops you clicking in the sea, so why must the server check the point as well?**

Client-side restrictions can be bypassed by sending requests directly to the API or modifying browser code. Therefore, the server must independently validate every incoming point before saving it. This ensures that invalid locations cannot enter the database, regardless of how the request is submitted.

### Question 4

**Why did posting fail only after you logged in to the admin?**

Django REST Framework uses session authentication and enforces CSRF protection for authenticated requests. Logging in to Django Admin creates an authenticated session in the browser. Consequently, POST requests must include a valid CSRF token in the `X-CSRFToken` header. Without that token, Django rejects the request.

### Question 5

**What happened in step 3 of Part 6.4, and who would it affect on a real site?**

When `escapeHtml()` was removed from the facility popup, the browser could interpret user-entered HTML as actual markup instead of displaying it as plain text. The test input containing an image element and an event handler demonstrated a cross-site scripting (XSS) vulnerability.

On a real website, this could affect other users who view the malicious facility popup. Injected scripts could execute in their browsers, potentially exposing session-related information or performing unwanted actions. Escaping user input prevents it from being interpreted as executable HTML.

### Question 6

**What must exist before this API can safely allow DELETE?**

The API must have authentication and appropriate authorization permissions so that only logged-in users with the required privileges can delete records. CSRF protection must also be enforced for authenticated session-based requests. Without these controls, unauthorized users could potentially delete facilities submitted by others.

## 10. Software and Environment Summary

| Component | Version / Configuration |
|---|---|
| Python | 3.13.9 |
| Django | 6.1.2 |
| Django REST Framework | 3.18.3 |
| djangorestframework-gis | 1.3.0 |
| django-filter | 26.2 |
| PostgreSQL | 18 |
| PostGIS | 3.6.0 |
| GDAL | 3.13.3 |
| Database | webgis |
| Spatial reference system | EPSG:4326 |
| Map library | Leaflet 1.9.4 |

## 11. Conclusion

The laboratory successfully extended the Lab 4 Web GIS project into a spatial application with both read and write capabilities.

The district API provided GeoJSON data with bounding-box and attribute filtering. Loading districts by map extent reduced unnecessary data transfer, with the strongest reduction observed at zoom level 11, where only 3 districts and 20.3 KB were returned compared with the complete dataset of 160 districts and 935 KB.

The facility model and API enabled users to add point features while ensuring that incoming locations and facility categories were validated. The interactive Leaflet map integrated facility display, data collection, CSRF protection, and safe handling of user-entered text.

Finally, the 25 km distance filter successfully identified 11 facilities around NUST. Overall, the laboratory demonstrated how Django REST Framework, GeoDjango, PostGIS, and Leaflet can be integrated to develop a functional spatial data collection and querying application.

## 12. GitHub Submission

**Repository:**  
https://github.com/theayeshaamjad/WebGIS-540000

**Lab 5 folder:**  
https://github.com/theayeshaamjad/WebGIS-540000/tree/main/Lab%205

**Report:**  
https://github.com/theayeshaamjad/WebGIS-540000/blob/main/Lab%205/report.md
