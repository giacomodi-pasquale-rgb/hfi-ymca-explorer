"""Rebuild map payload and screening measures from repository inputs; standard library only."""
import json,csv,math,statistics
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];D=ROOT/'data'
nmtc={r['GEOID']:r for r in csv.DictReader((D/'nmtc_nyc_official.csv').open())}
h=json.loads((D/'hfi_tracts.geojson').read_text());ys=json.loads((D/'ymca_locations.geojson').read_text())['features']
def km(lon,lat,x,y):
 a,b=map(math.radians,[lat,y]);v=math.sin((b-a)/2)**2+math.cos(a)*math.cos(b)*math.sin(math.radians(x-lon)/2)**2
 return 6371*2*math.asin(min(1,math.sqrt(v)))
def xy(lon,lat):return ((lon+74.27)*1250,(40.94-lat)*1650)
def path(g):
 polys=[g['coordinates']] if g['type']=='Polygon' else g['coordinates'];s=[]
 for poly in polys:
  for ring in poly:
   pp=[]
   for lon,lat,*_ in ring:
    pt=tuple(round(v,1) for v in xy(lon,lat))
    if not pp or pp[-1]!=pt:pp.append(pt)
   if len(pp)>2:s.append('M'+'L'.join(f'{x},{y}' for x,y in pp)+'Z')
 return ''.join(s)
values=sorted(float(f['properties']['hfi_v1_1']) for f in h['features']);breaks=[values[int(p*(len(values)-1))] for p in [.2,.4,.6,.8]];q=values[int(.75*(len(values)-1))]
rows=[];tracts=[]
for f in h['features']:
 p=f['properties'];official=nmtc[p['GEOID']];lon,lat=float(p['lon_t']),float(p['lat_t']);distances=sorted((km(lon,lat,*z['geometry']['coordinates']),i) for i,z in enumerate(ys));dist,idx=distances[0];score=float(p['hfi_v1_1']);priority=int(score>=q and dist>2)
 r={'GEOID':p['GEOID'],'borough':p['borough'],'population':p['population'],'hfi_v1_1':score,'nearest_ymca':ys[idx]['properties']['name'],'nearest_ymca_id':ys[idx]['properties']['id'],'distance_km':round(dist,6),'branches_within_1km':sum(d<=1 for d,i in distances),'branches_within_2km':sum(d<=2 for d,i in distances),'high_hfi_over_2km':priority};r.update(nmtc_eligible=official['lic_eligible'],nmtc_severe=official['severe_distress'],nmtc_deep=official['deep_distress']);rows.append(r)
 tracts.append({'p':path(f['geometry']),'g':p['GEOID'],'b':p['borough'],'h':score,'d':round(dist,6),'n':r['nearest_ymca'],'pop':p['population'],'priority':priority,'e':official['lic_eligible']=='YES','s':official['severe_distress']=='YES','deep':official['deep_distress']=='YES','pov':official['poverty_percent'],'mfi':official['benchmarked_family_income_ratio']})
points=[{'x':round(xy(*z['geometry']['coordinates'])[0],2),'y':round(xy(*z['geometry']['coordinates'])[1],2),**z['properties']} for z in ys]
summary={}
for borough in ['All NYC','Bronx','Brooklyn','Manhattan','Queens','Staten Island']:
 rr=rows if borough=='All NYC' else [r for r in rows if r['borough']==borough];summary[borough]={'tracts':len(rr),'median_km':statistics.median(r['distance_km'] for r in rr),'screen_tracts':sum(r['high_hfi_over_2km'] for r in rr),'nmtc_eligible':sum(r['nmtc_eligible']=='YES' for r in rr),'nmtc_severe':sum(r['nmtc_severe']=='YES' for r in rr),'nmtc_deep':sum(r['nmtc_deep']=='YES' for r in rr),'screen_and_nmtc_eligible':sum(r['high_hfi_over_2km'] and r['nmtc_eligible']=='YES' for r in rr)}
payload={'tracts':tracts,'ys':points,'q':q,'breaks':breaks,'summary':summary,'snapshot':'2026-11-30','nmtc_coverage':{'official_nyc_tracts':len(nmtc),'hfi_matched':len(rows),'official_not_in_hfi':len(set(nmtc)-{r['GEOID'] for r in rows})}}
# District overlap is a separate geography annotation, never a Gallup tract estimate.
cd={r['GEOID']:r for r in csv.DictReader((D/'ny11_tract_overlap.csv').open())}
for t in tracts:
 t['cd11']=cd[t['g']]['overlap_class'];t['cd11_fraction']=float(cd[t['g']]['tract_area_fraction_in_district'])
boundary=json.loads((D/'ny11_cd119.geojson').read_text())['features'][0]
payload['district11']={'path':path(boundary['geometry']),'summary':json.loads((D/'district11_summary.json').read_text()),'sources':json.loads((D/'district11_sources.json').read_text())}
(ROOT/'data.js').write_text('window.HFI_YMCA_DATA='+json.dumps(payload,separators=(',',':'))+';\n')
with (D/'tract_screening.csv').open('w') as fp:w=csv.DictWriter(fp,list(rows[0]));w.writeheader();w.writerows(rows)
(D/'summary.json').write_text(json.dumps(summary,indent=2))
assert len(rows)==2229 and len(ys)==24
assert len(set(r['GEOID'] for r in rows))==2229
assert len(set(z['properties']['id'] for z in ys))==24
print(json.dumps(summary,indent=2))
