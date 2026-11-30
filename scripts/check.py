"""Check source integrity, data scope and derived results before publication."""
import json,csv,re,math
from pathlib import Path
P=Path(__file__).resolve().parents[1];D=P/'data'
h=json.loads((D/'hfi_tracts.geojson').read_text())['features'];y=json.loads((D/'ymca_locations.geojson').read_text())['features'];r=list(csv.DictReader((D/'tract_screening.csv').open()));s=json.loads((D/'summary.json').read_text())
assert len(h)==len(r)==2229 and len(y)==24
assert len({f['properties']['GEOID'] for f in h})==2229
assert len({f['properties']['id'] for f in y})==24
assert {f['properties']['name'] for f in y}>={'Park Slope Armory YMCA','Dodge YMCA','Long Island City YMCA','Chinatown YMCA'}
assert not any('International' in f['properties']['name'] for f in y)
assert sum(f['properties']['membership']=='not_offered_per_branch_page' for f in y)==2
for f in y:
 assert set(f['properties'])=={'id','name','borough','address','url','source_url','reviewed','status','membership','coordinate_quality'}
 assert f['properties']['url'].startswith('https://ymcanyc.org/locations/')
 assert -74.3<f['geometry']['coordinates'][0]<-73.65 and 40.45<f['geometry']['coordinates'][1]<40.95
for f,row in zip(h,r):
 assert f['properties']['GEOID']==row['GEOID']
 assert float(f['properties']['hfi_v1_1'])==float(row['hfi_v1_1'])
 assert math.isfinite(float(row['distance_km'])) and float(row['distance_km'])>=0
 assert 0<=int(row['branches_within_1km'])<=int(row['branches_within_2km'])<=24
assert s['All NYC']['screen_tracts']==sum(int(row['high_hfi_over_2km']) for row in r)==400
assert sum(s[b]['tracts'] for b in s if b!='All NYC')==2229
assert len(re.findall(r'<section id=',(P/'index.html').read_text()))==3
for filename in ['styles.css','app.js','data.js','README.md','data/provenance.json']:assert (P/filename).is_file()
print('PASS: inventory, restricted-site flags, public-only YMCA schema, tract integrity and screening totals.')
# Official flags must be exact, complete matches; missing data are never treated as NO.
official={r['GEOID']:r for r in csv.DictReader((D/'nmtc_nyc_official.csv').open())}
assert len(official)==2327 and len(set(official)-{row['GEOID'] for row in r})==98
for row in r:
 o=official[row['GEOID']]
 assert row['nmtc_eligible']==o['lic_eligible'] and row['nmtc_severe']==o['severe_distress'] and row['nmtc_deep']==o['deep_distress']
assert s['All NYC']['nmtc_eligible']==1194 and s['All NYC']['nmtc_severe']==806 and s['All NYC']['nmtc_deep']==338
assert s['All NYC']['screen_and_nmtc_eligible']==113 and s['Brooklyn']['screen_and_nmtc_eligible']==31
print('PASS: 2,229 exact official joins, 98 uncovered tracts documented, flags preserved, overlap counts verified.')
