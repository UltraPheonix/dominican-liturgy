# js/places.js from the IANA time zone database on this machine (/usr/share/zoneinfo): every country, its time zones, and the
# countries that print on Letter paper. Run: python3 tools/place/make.py
import json, os
Z = '/usr/share/zoneinfo/'
names = {}
for l in open(Z + 'iso3166.tab'):
    if l.startswith('#') or not l.strip(): continue
    cc, n = l.rstrip('\n').split('\t')[:2]; names[cc] = n
tz, first = {}, {}
for l in open(Z + 'zone.tab'):
    if l.startswith('#') or not l.strip(): continue
    f = l.rstrip('\n').split('\t'); tz[f[2]] = f[0]; first.setdefault(f[0], f[2])
alias = {'Asia/Calcutta': 'IN', 'Asia/Saigon': 'VN', 'Asia/Katmandu': 'NP', 'Asia/Rangoon': 'MM', 'Europe/Kiev': 'UA', 'America/Buenos_Aires': 'AR',
         'Atlantic/Faeroe': 'FO', 'Pacific/Truk': 'FM', 'Pacific/Ponape': 'FM', 'America/Indianapolis': 'US', 'America/Louisville': 'US',
         'Australia/Canberra': 'AU', 'US/Eastern': 'US', 'US/Central': 'US', 'US/Mountain': 'US', 'US/Pacific': 'US', 'Canada/Eastern': 'CA',
         'Asia/Ulan_Bator': 'MN', 'Europe/Belfast': 'GB', 'Asia/Istanbul': 'TR'}
for k, v in alias.items(): tz.setdefault(k, v)
letter = ['US', 'CA', 'MX', 'CL', 'CO', 'CR', 'DO', 'GT', 'NI', 'PA', 'PR', 'PH', 'SV', 'VE']
names.update({'GB': 'United Kingdom', 'US': 'United States', 'VA': 'Vatican City', 'KR': 'South Korea', 'KP': 'North Korea', 'RU': 'Russia',
              'VN': 'Vietnam', 'BO': 'Bolivia', 'VE': 'Venezuela', 'IR': 'Iran', 'TW': 'Taiwan', 'SY': 'Syria', 'LA': 'Laos', 'TZ': 'Tanzania',
              'MD': 'Moldova', 'CD': 'Congo (Kinshasa)', 'CG': 'Congo (Brazzaville)', 'CZ': 'Czechia', 'FM': 'Micronesia', 'PS': 'Palestine',
              'BN': 'Brunei', 'MK': 'North Macedonia', 'CI': 'Côte d’Ivoire', 'TR': 'Türkiye'})
out = os.path.join(os.path.dirname(__file__), '..', '..', 'js', 'places.js')
open(out, 'w').write("/* places (js/ui.js OPPlace, the first-open \"Where are you?\"): every country by its ISO code, the time zones of each (from the\n"
  "   IANA time zone database's zone.tab and iso3166.tab, 2026), and the countries that print on Letter paper. Made by\n   tools/place/make.py. */\n"
  "window.OPPlaceData = " + json.dumps({'names': names, 'tz': tz, 'first': first, 'letter': letter}, ensure_ascii=False, separators=(',', ':')) + ';\n')
print(len(names), 'countries,', len(tz), 'time zones')
