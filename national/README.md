# National HFI × YMCA research pilot

Published 3 December 2026 as a separate national view of the HFI–YMCA explorer.

The national HFI v2 pilot covers 83,344 scored tract reference points across the 50 states and DC. It is a separately calibrated, partial-source hospital/safety-net access proxy, not a reproduction of NYC HFI v1.1 or a clinically validated patient-level fragmentation measure. NYC remains a separate view.

The YMCA working set has 2,140 mapped location groups. Two Puerto Rico groups are staged separately; 200 source-coded camps and one officially reviewed outdoor program site are excluded from proximity. Non-camp branches and facility-coded associations form the broad scenario, with branch-record and facility-code alternatives. Organizational level is not proof of site function. Operating status, program availability, eligibility and national completeness remain unverified outside the specific NYC public-directory review.

Two test fixtures are excluded. Identical-address co-located records are represented once; the identifier conflict and coordinate review queues remain auditable. The 24 reviewed NYC public-directory sites replace the 25 source NYC records, preserving Park Slope Armory and membership flags while holding International.

HFI values are unchanged by YMCA integration. Nearest-candidate distances are great-circle reference-point distances across state boundaries, not travel times. The high-HFI screen uses a fixed national 75th percentile and exploratory 2/5/10/25 km thresholds. Camps do not change the exposure index. Cross-border alternatives outside the included jurisdictions are not represented. No causal YMCA effect is estimated.

## Sources and source use

Selected location fields originate from the [Y-USA ArcGIS item](https://ymcausa.maps.arcgis.com/home/item.html?id=054a4cde5ecf4e628337c82fbf7b60e5), reviewed 3 December 2026. The location service is publicly queryable. Its original usage notes are preserved in `data/ymca_inventory_audit.json`; they do not clearly grant unrestricted republication. Publication was expressly authorized by the project owner. This does not assert a third-party open-data license, source-owner clearance, or YMCA endorsement.

No credentials, executive-contact fields, operating revenue or member data are distributed. Y-USA systems were not modified. Census comparisons are independent address-range geocodes, not certified entrances; source points were not automatically replaced by Census geocodes. The targeted 14-case review corrected five physical coordinates, merged one duplicate, separated one outdoor program site and supported two existing source pins. Six coordinates remain unresolved. The evidence ledger preserves original points and official evidence links. Five specified inventory/coordinate comparisons now expose stable and scenario-dependent screens, nationally and by state. These comparisons are not clinical validation or estimates of causal effects.

The methods on the page and JSON metadata describe provider coverage, geocoding holds, national calibration, exploratory thresholds, coordinate and inventory sensitivities, missingness, population eligibility and all remaining limitations. Inputs retain their respective rights. Do not use this pilot for clinical, financing or operational eligibility decisions.

## Included files

`index.html`, `pilot.js` and `pilot-data.js` provide a buildless browser view. `data/` contains selected location records, audit queues, unchanged HFI pilot outputs and separate derived YMCA exposures. Raw ArcGIS extracts, full provider registries, private contacts, member data and local cache files are excluded.
