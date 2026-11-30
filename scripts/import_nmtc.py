"""Extract NYC records and official flags from the CDFI workbook; never recalculate eligibility."""
import argparse,zipfile,xml.etree.ElementTree as E,csv,json,hashlib
from pathlib import Path
ap=argparse.ArgumentParser();ap.add_argument('workbook',type=Path);args=ap.parse_args()
ROOT=Path(__file__).resolve().parents[1];D=ROOT/'data';z=zipfile.ZipFile(args.workbook);ns={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
ss=[''.join(si.itertext()) for si in E.fromstring(z.read('xl/sharedStrings.xml'))]
def rows(path):
 for _,row in E.iterparse(z.open(path),events=['end']):
  if row.tag.endswith('}row'):
   d={}
   for c in row:
    v=c.find('s:v',ns);value=v.text if v is not None else ''
    if c.get('t')=='s':value=ss[int(value)]
    d[''.join(k for k in c.get('r') if k.isalpha())]=value
   yield d;row.clear()
cols={'A':'GEOID','B':'metro_designation','C':'lic_eligible','D':'poverty_percent','E':'poverty_qualifier','F':'benchmarked_family_income_ratio','G':'income_qualifier','H':'unemployment_percent','I':'county_fips','J':'state','K':'county','L':'unemployment_national_ratio','M':'poverty_universe_population','N':'high_migration_rural_deep','O':'severe_distress','P':'deep_distress'}
records=[];headers={}
for i,r in enumerate(rows('xl/worksheets/sheet1.xml')):
 if i==1:headers={cols[c]:r.get(c,'') for c in cols}
 if i>1 and r.get('A','')[:5] in ['36005','36047','36061','36081','36085']:
  records.append({name:r.get(c,'').strip() for c,name in cols.items()})
assert len(records)==2327 and len({r['GEOID'] for r in records})==2327
for r in records:
 for key in ['lic_eligible','severe_distress','deep_distress']:assert r[key] in ['YES','NO'],(r['GEOID'],key,r[key])
with (D/'nmtc_nyc_official.csv').open('w') as fp:w=csv.DictWriter(fp,list(cols.values()));w.writeheader();w.writerows(records)
notes=[r for r in rows('xl/worksheets/sheet2.xml')]
(D/'nmtc_source_metadata.json').write_text(json.dumps({'source_url':'https://www.cdfifund.gov/system/files/2026-09/NMTC_LIC_Eligibility_Dataset_9_3_2026.xlsx','source_index':'https://www.cdfifund.gov/documents/geographic-reports/','retrieved':'2026-11-30','workbook_sha256':hashlib.sha256(args.workbook.read_bytes()).hexdigest(),'sheet':'2016-2020','official_geography':'2020 census tracts','acs_period':'2016-2020','release_note':'September 2026 reformat; workbook notes say no eligibility changes','nyc_rows':len(records),'data_dictionary':headers,'notes':notes,'income_units_note':'Column F values are stored as ratios (e.g. 0.8 = 80%), despite percent wording in header. Official flags are used unchanged.'},indent=2))
print('Extracted',len(records),'NYC official records')
