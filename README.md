# HFI × YMCA NYC Community Access Explorer

An exploratory map of healthcare fragmentation and publicly documented YMCA locations in New York City, prepared by Giacomo DiPasquale for discussion with YCorps and collaborators. This is independent research; no YMCA or YCorps endorsement is implied.

The map combines the available HFI Explorer corrected tract release v1.1 (2,229 census tracts) with a public-directory-reconciled YMCA inventory (24 program locations). Original HFI values and geometries are unchanged. YMCA proximity is a separate exposure, not part of a recalculated HFI.

## What changed

- Added Park Slope Armory, missing from the initial ArcGIS association extract.
- Held International Branch outside the primary inventory because it is not separately listed in the public directory. This is not proof of closure.
- Excluded the association-office record from service-site counts.
- Retained Dodge, Long Island City and Chinatown as publicly listed program locations without rewriting the original internal Facility/Non-Facility definitions.
- Marked Flatbush and Ridgewood as program sites where facility membership is not offered, according to their official branch pages.
- Standardized public names, addresses, links and coordinates using the official directory. Documented discrepancies rather than treating one geocode as ground truth.

## What the map shows

Choose a borough and view original HFI, proximity to a YMCA, or an exploratory screening rule: citywide top-quartile HFI and more than 2 km from a mapped location. Click a tract or site for details. Site markers are keyboard-accessible; controls and sections have accessible labels. The map makes no API calls or location requests and uses no analytics or external map tiles.

The updated version yields 400 tracts meeting the screening rule, versus 397 in the original overlay. Both inventory and coordinate sources changed, so this is not an intervention effect. Brooklyn's count remains 83; equal counts do not establish identical tract membership.

## Methods and limitations

Distances are Haversine great-circle kilometres from the supplied tract `lat_t`/`lon_t` reference points. They are not network distance or travel time. Reference points are not assumed to be population-weighted centroids. Summaries are unweighted across all supplied tracts, including potentially unpopulated areas.

The primary layer uses map coordinates published by the official public directory, reviewed 30 November 2026. Positions are not validated entrances or network access nodes. Among 23 matched source records, alternative coordinates differ by 18–339 metres (median 183 metres), with 22 over 100 metres. These differences could reflect geocoding, generalization, displacement, or other source methods. Neither source is certified as ground truth.

The branch inventory is documentary, not phone- or owner-confirmed. Presence does not establish clinical program availability, affordability, eligibility, capacity, or hours. Outside-NYC alternatives are not included. Water crossings, roads, walking and transit barriers are not modeled. The 2 km threshold is an analyst-selected screen, not a service standard. Original HFI source and geography vintages need confirmation before inference.

No model of association, spatial regression, causal impact, or health benefit has been estimated here. The initial question is where YMCA resources and high-fragmentation neighborhoods overlap. Whether access changes health or navigation outcomes requires independent outcomes and an appropriate research design.

## Public data only

`data/ymca_locations.geojson` includes only names, addresses, boroughs, branch URLs, directory coordinates and public-source review notes. Restricted ArcGIS raw extracts, membership records, organizational contact fields and revenue are intentionally not distributed. Source data retain their respective rights; public availability does not imply unrestricted licensing. No blanket data license is asserted.

`data/hfi_tracts.geojson` is a reduced-field copy of the supplied project HFI release with unchanged geometry and HFI values. Its `surface_version` is `HFI_v1_1_corrected_actual_provider_density_cms_acute_enforced`. The release is an available project snapshot, not an assertion that it is the latest research dataset.

## Sources

- [YMCA of Greater New York public directory](https://ymcanyc.org/locations)
- [Park Slope Armory](https://ymcanyc.org/locations/park-slope-armory-ymca)
- [Dodge](https://ymcanyc.org/locations/dodge-ymca)
- [Long Island City](https://ymcanyc.org/locations/long-island-city-ymca)
- [Chinatown](https://ymcanyc.org/locations/chinatown-ymca)
- [Flatbush](https://ymcanyc.org/locations/flatbush-ymca)
- [Ridgewood](https://ymcanyc.org/locations/ridgewood-ymca)

## Reproduce and preview

Python 3, standard library only:

```sh
python3 scripts/build.py
python3 scripts/check.py
python3 -m http.server 8000
```

Open `http://localhost:8000`. The static site also works by opening `index.html` directly. The build regenerates `data.js`, `data/tract_screening.csv` and `data/summary.json` from repository inputs. No authenticated ArcGIS access is required.

## Files

- `index.html`, `styles.css`, `app.js`: presentation and interactions.
- `data.js`: generated compact display geometry and screening measures.
- `data/hfi_tracts.geojson`: HFI input; original geometry, limited public fields.
- `data/ymca_locations.geojson`: reconciled public-directory input.
- `data/tract_screening.csv`: derived tract measures.
- `data/summary.json`: unweighted borough summaries.
- `scripts/build.py`: exact distance, screening and map-payload calculations.
- `scripts/check.py`: consistency and distribution checks.
- `data/provenance.json`: source and reconciliation notes.

## Before formal research or operational use

Confirm active inventory, program eligibility, the internal classification definitions, authoritative coordinates and source-use permissions with YMCA. Compare coordinate/inventory scenarios, validate walking/transit access, align years, assess spatial autocorrelation and confounding, and conduct population/boundary/threshold sensitivity checks. Do not add YMCA presence to HFI and then interpret the mechanically altered score as evidence of an effect.

## Version 0.3 — official NMTC geography

Added the CDFI Fund's [September 2026 workbook](https://www.cdfifund.gov/system/files/2026-09/NMTC_LIC_Eligibility_Dataset_9_3_2026.xlsx), sheet `2016-2020`, using 2020 tract GEOIDs and 2016–2020 ACS data. The source notes state that September 2026 involved formatting, not eligibility changes. The official `LIC`, severe-distress, and deep-distress flags are preserved unchanged. No eligibility is inferred from HFI's household income or poverty fields.

All 2,229 HFI IDs match. The official NYC dataset has 2,327 tracts; 98 absent from HFI are outside the map and never coded as zero HFI or low need. The exact-ID join verifies identifier compatibility, not complete geometry-vintage or address-level eligibility. No spatial interpolation or family-income imputation is performed. Confirm boundaries and use CIMS/project review before operational decisions.

Within the mapped HFI subset: 1,194 tracts have the official LIC flag, 806 the severe-distress flag, and 338 the deep-distress flag. Flags overlap. There are 113 tracts meeting both LIC eligibility and the existing high-HFI/>2 km YMCA proximity screen, including 31 in Brooklyn. These are exploratory overlap counts, not a list of qualifying investments or recommended sites.

The map adds an NMTC view and a filter by official flags. Display categories apply deep, severe, other LIC, then non-LIC precedence; filters operate on original flags. Project qualification, transaction structure and financing availability require CDE/qualified financing review. No individual, organization, or project eligibility decision is made here.

Additional public files:

- `data/nmtc_nyc_official.csv`: all 2,327 official NYC records, not just matched tracts.
- `data/nmtc_source_metadata.json`: original headers, notes, source URL and workbook SHA-256. Column F stores a ratio despite percent wording in the heading; eligibility flags are not recalculated from this value.
- Derived CSV now includes unchanged official flags; `summary.json` includes mapped overlap counts.

To regenerate the official NYC extract, download the linked workbook locally and run:

```sh
python3 scripts/import_nmtc.py /path/to/NMTC_LIC_Eligibility_Dataset_9_3_2026.xlsx
python3 scripts/build.py
python3 scripts/check.py
```


## Version 0.4 — District 11 contextual profile (3 December 2026)

Adds a dedicated NY-11 profile, matching Census boundary, map selection and split-tract sensitivity. The profile cites three selected findings from the user-supplied West Health–Gallup District 11 report (major cost burden 28%, appointment wait-time delays 44%, medical location/distance barriers 12%). These are 2026 MRP district estimates, not direct district survey percentages. Survey dates: 18 May–5 July 2026; national n=21,772. The original scorecard, wording, design, full table and PDF are not redistributed. No bulk Gallup data are collected or published. Findings are attributed with a link to the original report tool and methodology; source rights remain with Gallup. Broader republication or bulk integration needs appropriate permission. See [Gallup permissions](https://www.gallup.com/corporate/198173/gallup-permissions.aspx).

### Geography and interpretation

- Census TIGERweb Legislative layer 8, **119th Congressional Districts; ACS 2025 – January 1, 2025 vintage**, filtered to `GEOID=3611`. The service's current default layer 0 is 120th Congress and is not used. Gallup retains 119th geography for New York; its 2026 redistricting adjustment concerns nine other states.
- Source polygon is pinned in `data/ny11_cd119.geojson`; URL, query and SHA-256 appear in `data/district11_sources.json`.
- Intersect original supplied HFI polygons against the district in EPSG:5070. Count intersections only above both 1 m² and 0.001% of tract geometry area. Tracts at least 99.9% within are classified `inside`; other retained overlaps are `split`. Geometry area may include water. No population is assigned by area.
- **212** supplied HFI tract geometries overlap: **120 Staten Island, 92 Brooklyn**. **196** are substantially within; **16** are partial overlaps. The map clips tract display to the district boundary while retaining whole-tract values. The profile compares all overlapping tracts with the substantially-within subset. Full HFI geometry-vintage certification remains outstanding.
- Unweighted whole-tract HFI median: 0.407 versus 0.446 excluding partial tracts. Median nearest-YMCA reference-point proximity: 3.86 km versus 3.87 km excluding partial tracts. High-HFI/>2 km screen: 90 versus 87; official LIC flags: 84 versus 72; both conditions together: 26 versus 24. These are descriptive tract counts, not people, eligible investments or population estimates.
- Two published YMCA points fall inside the polygon: Broadway and South Shore. Nearest-site calculations still consider all 24 NYC sites, including sites outside the district. Sites outside NYC remain excluded. Directory coordinates are not entrance-validated.
- District survey estimates are never copied into tract fields, downscaled, averaged with HFI or used as a validation outcome. No confidence intervals, significance tests, district rankings or YMCA effects are invented. The provided scorecard omits district-specific intervals and sample sizes. Gallup's technical report describes state-aggregate validation for 2026, without an independent district-targeted validation sample. National/state margins of error do not apply to district MRP estimates.
- Gallup's medical-professional location measure and our YMCA proximity measure concern different services. Survey, district boundary, HFI, YMCA and NMTC vintages differ. The 98 official NYC NMTC records outside HFI remain excluded; completeness of HFI coverage within NY-11 is not certified.

### Rebuild

`build_district.py` requires Shapely 2.2+ and pyproj 3.8+; the ordinary map build remains standard-library only. Inputs are pinned, so reconstruction makes no external requests. Rebuild base tract measures first if HFI/YMCA inputs change, then rebuild the district audit, then rebuild the browser payload again:

```sh
python3 scripts/build.py
python3 scripts/build_district.py
python3 scripts/build.py
python3 scripts/check.py
```

For a fresh setup, the committed district audit/summary allow `build.py` to run before the spatial dependencies are installed. To regenerate the spatial audit, install `scripts/requirements-spatial.txt` in an isolated environment. Sources and thresholds are recorded; manually verify cited findings against the original report before updating their values. Gallup is not queried by any build script.

Additional public files: `data/ny11_tract_overlap.csv` (all supplied HFI tract classifications), `data/district11_summary.json` (descriptive geographic summaries), and `data/district11_sources.json` (source and uncertainty notes). The profile includes a print option for a meeting brief. Only NY-11 has a contextual profile in this release; no estimates are fabricated for other districts.


## National research pilot — 3 December 2026

Added [`national/`](national/) as a separately labeled public HFI v2–YMCA research pilot. The original NYC data and scores are unchanged. The national view preserves source-use notes, unverified site classifications, provider gaps, geocoding sensitivities and the lack of clinical/causal validation. See its methods and `national/README.md` before interpreting the results.
