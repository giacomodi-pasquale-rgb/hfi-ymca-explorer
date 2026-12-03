"""Audit NY-11 overlaps without assigning district survey estimates to tracts.
Requires shapely and pyproj; inputs are pinned local public files, no network calls.
"""
import csv, json, statistics
from pathlib import Path
import shapely
from shapely.geometry import shape, Point
from pyproj import Transformer
ROOT=Path(__file__).resolve().parents[1]; D=ROOT/'data'
boundary=json.loads((D/'ny11_cd119.geojson').read_text())
f=boundary['features'][0]
assert len(boundary['features'])==1 and f['properties']['GEOID']=='3611' and f['properties']['CDSESSN']=='119'
g=shape(f['geometry']);assert g.is_valid
project=Transformer.from_crs(4326,5070,always_xy=True).transform
district=shapely.transform(g,project,interleaved=False)
hfi=json.loads((D/'hfi_tracts.geojson').read_text())['features']
screen={r['GEOID']:r for r in csv.DictReader((D/'tract_screening.csv').open())}
rows=[]
for f in hfi:
 p=f['properties']; geo=shape(f['geometry']);assert geo.is_valid
 projected=shapely.transform(geo,project,interleaved=False); area=projected.intersection(district).area
 fraction=max(0,min(1,area/projected.area))
 overlap=area>1 and fraction>0.00001
 status=('inside' if fraction>=.999 else 'split') if overlap else 'outside'
 rows.append({'GEOID':p['GEOID'],'borough':p['borough'],'district':'3611','overlap_class':status,'tract_area_fraction_in_district':round(fraction,9),'intersection_area_m2':round(area,3),'reference_point_in_district':int(g.covers(Point(float(p['lon_t']),float(p['lat_t']))))})
with (D/'ny11_tract_overlap.csv').open('w') as fp:
 w=csv.DictWriter(fp,list(rows[0]));w.writeheader();w.writerows(rows)
def summarize(classes):
 selected=[r for r in rows if r['overlap_class'] in classes];rr=[screen[r['GEOID']] for r in selected]
 return {'tracts':len(rr),'median_hfi':statistics.median(float(r['hfi_v1_1']) for r in rr),'median_distance_km':statistics.median(float(r['distance_km']) for r in rr),'screen_tracts':sum(int(r['high_hfi_over_2km']) for r in rr),'nmtc_eligible':sum(r['nmtc_eligible']=='YES' for r in rr),'nmtc_severe':sum(r['nmtc_severe']=='YES' for r in rr),'nmtc_deep':sum(r['nmtc_deep']=='YES' for r in rr),'screen_and_nmtc_eligible':sum(int(r['high_hfi_over_2km']) and r['nmtc_eligible']=='YES' for r in rr),'borough_counts':{b:sum(r['borough']==b for r in rr) for b in sorted({r['borough'] for r in rr})}}
ys=json.loads((D/'ymca_locations.geojson').read_text())['features']
sites=[f['properties']['id'] for f in ys if g.covers(shape(f['geometry']))]
result={'profile_id':'NY-11','overlapping_tracts':summarize({'inside','split'}),'substantially_within_tracts':summarize({'inside'}),'split_tracts':sum(r['overlap_class']=='split' for r in rows),'ymca_site_ids':sites,'ymca_site_count':len(sites),'geometry_software':{'shapely':shapely.__version__},'population_estimate_computed':False,'gallup_tract_estimates_computed':False}
(D/'district11_summary.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
