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
