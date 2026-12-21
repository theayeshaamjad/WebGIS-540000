# Web GIS Laboratory 5
## A Spatial API: Querying and Collecting Data with GeoDjango

**Course:** Web GIS Laboratory  
**Programme:** MS Remote Sensing and GIS  
**Institute:** Institute of Geographical Information Systems (IGIS), NUST  
**Submitted to:** Dr. Shahid Nawaz Khan  
**Submitted by:** Ayesha Amjad  
**CMS ID:** 540000  

**GitHub Repository:** [WebGIS-540000](https://github.com/theayeshaamjad/WebGIS-540000)  
**Lab 5 Folder:** [View Lab 5 on GitHub](https://github.com/theayeshaamjad/WebGIS-540000/tree/main/Lab%205)

---

## Objective

The objective of this lab was to develop a spatial API using Django REST Framework, GeoDjango and PostGIS, and integrate it with an interactive Leaflet map. The implementation includes spatial and attribute filtering, a facility model, validation of incoming GeoJSON points, and interactive data collection through the map.

The lab also demonstrates how server-side spatial queries can reduce unnecessary data transfer and improve the efficiency of web-based GIS applications.

---

## Checkpoint 1 — Django Project Setup and Environment

![Checkpoint 1a — Django project and environment setup](screenshots/CP%201%20a.png)

*Figure 1.1: Django project setup and environment verification.*

![Checkpoint 1b — Installed software and package versions](screenshots/CP%201%20b.png)

*Figure 1.2: Software and package version verification.*

The Lab 5 project was prepared using the existing GeoDjango project and PostGIS database from Lab 4. A separate project environment was used, and the required API libraries were installed.

The installed libraries include Django REST Framework, Django REST Framework GIS and Django Filter.

The database connection and district records were verified before proceeding.

**District count:** 160 records.

### Installed Python packages

The following packages were recorded in `requirements.txt`:

```text
asgiref==3.13.0
Django==6.1.2
django-filter==26.2
djangorestframework==3.18.3
djangorestframework-gis==1.3.0
psycopg==3.3.6
psycopg-binary==3.3.6
pypdf==7.2.0
sqlparse==0.6.0
tzdata==2026.5
```

---

## Checkpoint 2 — First Spatial API

![Checkpoint 2 — Django REST Framework API root](screenshots/CP%202%20api%20root.png)

*Figure 2.1: API root displaying the available API endpoints.*

![Checkpoint 2 — Individual district GeoJSON response](screenshots/CP%202%20district%201.png)

*Figure 2.2: Individual district returned through the browsable API.*

![Checkpoint 2 — JSON response size](screenshots/CP%202%20size%20json.png)

*Figure 2.3: District API response size in the browser.*

Django REST Framework was integrated into the project to expose the existing `District` model through a GeoJSON API.

A `DistrictSerializer` was created using `GeoFeatureModelSerializer`, while a read-only viewset provided access to district records.

A router was configured to generate the API URLs.

The following endpoints were tested:

- `/api/` — API root.
- `/api/districts/` — District GeoJSON collection.
- `/api/districts/ID/` — Individual district feature.
- `/api/districts/?format=json` — District data in JSON format.

The API successfully returned the district records from PostGIS.

---

## Checkpoint 3 — Spatial and Attribute Filtering

![Checkpoint 3 — Map at zoom level 6](screenshots/CP%203%20zoom%206.png)

*Figure 3.1: District features requested at zoom level 6.*

![Checkpoint 3 — Map at zoom level 9](screenshots/CP%203%20zoom%209.png)

*Figure 3.2: District features requested at zoom level 9.*

![Checkpoint 3 — Map at zoom level 11](screenshots/CP%203%20zoom%2011.png)

*Figure 3.3: District features requested at zoom level 11.*

Spatial filtering was implemented using `InBBoxFilter`, allowing the API to return only districts intersecting the current map extent.

Attribute filtering was implemented using `DjangoFilterBackend`, allowing users to request districts by province.

The following requests were tested:

```text
/api/districts/?province=Sindh

/api/districts/?in_bbox=74.0,31.2,74.7,31.8
```

The Leaflet map was updated to request district data according to the current map bounds. The `moveend` event triggers a new request after panning or zooming, while `AbortController` cancels an outdated request if a newer one is initiated.

### Part 3 — Measurement Table

| Map view | Districts returned | Response size |
|---|---:|---:|
| Full dataset | 160 | [Enter measured size] |
| Initial map view — Islamabad, zoom 9 | [Enter count] | [Enter size] |
| Zoomed out — zoom 6 | [Enter count] | [Enter size] |
| Zoomed in — Lahore, zoom 11 | [Enter count] | [Enter size] |

*Note: Enter the actual district counts and response sizes recorded in your browser Network panel. Use consistent units (KB or MB).*

The results demonstrate that loading by view reduces unnecessary data transfer when only a small geographical area is displayed. At smaller scales, more districts are visible, so the reduction is less significant.

---

## Checkpoint 4 — Facility Model and Django Admin

![Checkpoint 4 — Facilities in Django Admin](screenshots/CP4%20Facilities%20Admin.png)

*Figure 4.1: Facility records displayed in Django Admin.*

![Checkpoint 4 — Facility geometry and spatial index](screenshots/CP4%20SQL%20Geometry.png)

*Figure 4.2: SQL output showing the facility geometry column and spatial index.*

A new Django application named `facilities` was created to manage point-based geographic features.

The `Facility` model includes the following fields:

- `name` — Facility name.
- `kind` — Facility category.
- `added` — Automatically recorded creation date and time.
- `geom` — Point geometry stored in EPSG:4326.

The available facility categories are School, Health Facility, Water Point and Other.

The model was registered in Django Admin using `GISModelAdmin`, allowing spatial points to be added and managed through the administration interface.

The generated SQL was inspected to verify the geometry column and its spatial index.

---

## Checkpoint 5 — Spatial API and Data Validation

![Checkpoint 5 — Successful facility POST request](screenshots/CP5%20Valid%20POST.png)

*Figure 5.1: Successful POST request creating a new facility.*

![Checkpoint 5 — Invalid facility category](screenshots/CP5%20Invalid%20Kind.png)

*Figure 5.2: Validation response for an unsupported facility category.*

![Checkpoint 5 — Point outside Pakistan](screenshots/CP5%20Invalid%20Sea%20Point.png)

*Figure 5.3: Rejection of a point located outside Pakistan's districts.*

![Checkpoint 5 — Reversed coordinates](screenshots/CP5%20Reversed%20Coordinates.png)

*Figure 5.4: Rejection of incorrectly ordered GeoJSON coordinates.*

A `FacilitySerializer` was implemented to convert facility records into GeoJSON and validate incoming points.

The serializer uses a spatial containment query to determine which district contains each facility. The district name is returned through a calculated field rather than being stored separately.

The geometry validation checks whether an incoming point falls inside any district of Pakistan. Invalid points are rejected before being saved.

A `ModelViewSet` was configured to support GET and POST requests. PUT, PATCH and DELETE methods were restricted to prevent unauthorized modification or deletion through the public API.

### Validation tests

The following tests were performed:

| Test | Expected result |
|---|---|
| Valid facility inside Pakistan | HTTP 201 Created |
| Point in the Arabian Sea | Rejected because it is outside all districts |
| Invalid facility kind (`castle`) | Rejected by category validation |
| Reversed latitude and longitude | Rejected because the point is outside the district boundaries |

**Actual API error messages:** The corresponding validation responses are documented in the screenshots above. The exact response text can be transcribed here if required by the instructor.

---

## Checkpoint 6 — Interactive Facility Collection

![Checkpoint 6 — Interactive facility addition form](screenshots/CP6%20Add%20Form.png)

*Figure 6.1: Leaflet map displaying the interactive facility addition form.*

The Leaflet map was extended to support interactive facility collection.

Users can select the Add a Facility mode, click a location on the map, enter a facility name and category, and submit the information to the API.

The form sends a GeoJSON Feature through a POST request. The request includes the CSRF token in the `X-CSRFToken` header.

After a successful response, the newly created facility is added to the map without requiring a full page reload.

### Part 6.4 — Security and validation tests

The following four experiments were specified in the lab:

1. **Adding a facility in the Arabian Sea:** The server-side geometry validation should reject a point outside Pakistan's districts.
2. **Testing an HTML/JavaScript facility name:** A name containing an HTML image tag with an `onerror` event is used to test whether user input is safely displayed.
3. **Testing without HTML escaping:** Removing `escapeHtml()` allows unsafe user input to be interpreted as HTML, demonstrating a potential cross-site scripting vulnerability. The escaping function must be restored after testing.
4. **Testing CSRF protection:** After logging into Django Admin in the same browser, the map's POST request should include a valid CSRF token. Removing the `X-CSRFToken` header should cause the authenticated request to fail CSRF validation.

These tests demonstrate the importance of server-side validation, safe rendering of user input and CSRF protection when collecting geographic data through a web application.

*Note: Record the exact observed browser/API result for each experiment if it differs from the expected behaviour described above.*

---

## Checkpoint 7 — Distance-Based Facility Search (Bonus)

![Checkpoint 7 — Facilities within a 25 km radius](screenshots/CP7%2025km%20Search.png)

*Figure 7.1: Interactive search identifying facilities within a 25 km radius.*

The extension exercise implemented distance-based spatial filtering using `DistanceToPointFilter`.

The API was configured to accept a distance and a geographic reference point. The distance was specified in metres using `distance_filter_convert_meters = True`.

The following request was used to identify facilities within 25 km of NUST:

```text
/api/facilities/?dist=25000&point=72.9906,33.6423
```

The Leaflet map was also extended with a Find within 25 km mode. When a user clicks the map, a 25 km radius is displayed and the API returns the facilities located within that distance.

**Observed result:** 11 facilities were identified within the 25 km search radius.

---

## Answers to the Six Lab Questions

### Question 1

**From your Part 3 table: why does loading by view save so much at zoom 9 and so little at zoom 6? What would help at the scale of the whole country?**

At zoom 9, the map displays a relatively small geographical area, so only a fraction of the 160 districts needs to be requested. This significantly reduces the amount of data transferred.

At zoom 6, a much larger area is visible, meaning that most districts are still required. Consequently, the reduction in data transfer is smaller.

At the national scale, vector tiles and generalized geometries at different zoom levels would improve performance by reducing the amount of detail transferred and displayed.

### Question 2

**The facility's district is worked out each time it is sent, instead of being stored. Give one advantage and one cost.**

The main advantage is that the district assignment is calculated using the current administrative boundaries, preventing outdated district information if boundaries change.

The cost is additional spatial database processing because the containment query must be performed whenever the facility is serialized.

### Question 3

**The map already stops you clicking in the sea, so why must the server check the point as well?**

Client-side validation can be bypassed because users can modify browser code or send requests directly to the API.

Server-side validation ensures that invalid geographic points cannot be saved, regardless of how the request is submitted.

### Question 4

**Why did posting fail only after you logged in to the admin?**

Django's CSRF protection checks authenticated requests that use unsafe HTTP methods such as POST.

After logging into Django Admin, the browser sends the authentication session cookie. Django therefore requires a valid CSRF token with the POST request. Without the token, the request is rejected.

### Question 5

**What happened in step 3 of Part 6.4, and who would it affect on a real site?**

When `escapeHtml()` was removed, user-provided HTML could be interpreted by the browser instead of being displayed as plain text.

This creates a cross-site scripting (XSS) vulnerability. On a real website, it could affect other users who view the malicious facility popup, potentially allowing injected scripts to execute in their browsers.

### Question 6

**What must exist before this API can safely allow DELETE?**

Authentication and authorization must be implemented so that only permitted users can delete facility records.

The API should enforce appropriate permissions, ensuring that ordinary visitors cannot delete data submitted by other users. CSRF protection should also be maintained for authenticated browser requests.

---

## Software Versions

| Software | Verified version |
|---|---|
| Python | 3.13.9 |
| Django | 6.1.2 |
| Django REST Framework | 3.18.3 |
| Django Filter | 26.2 |
| Django REST Framework GIS | 1.3.0 |
| PostgreSQL | 18 |
| PostGIS | 3.6.0 |
| GDAL | 3.13.3 |
| GEOS | 3.15.0-CAPI-1.21.0 |

---

## Conclusion

This lab demonstrates the development of a spatial API using Django REST Framework, GeoDjango and PostGIS, integrated with an interactive Leaflet map.

District data was exposed through GeoJSON endpoints and optimized using spatial and attribute filtering. A separate facility model was implemented to support point-based data collection, spatial validation and district identification.

The interactive map allows users to add facilities through POST requests while applying CSRF protection and safe HTML rendering. The optional distance-based search further demonstrates how PostGIS can perform efficient spatial queries.

Overall, the project demonstrates how a database-backed web GIS can support spatial data visualization, querying and collection through a structured API.

---


