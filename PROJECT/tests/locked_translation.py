"""P098 only. Verify the archived and revised bytes independently from build.py."""
import hashlib
def checked_edition(record):
 if record['id']!='P098':return
 t=record['translations']
 assert hashlib.sha256(t['en'].encode()).hexdigest()=='b2f73176a96fa5281d27384e99145f8fe990cb8b34ac96dc484c8442fb33631a'
 assert 'hasil HTML [FILE]' in t['id']
 intro='Improve readability of the HTML output in '
 t['en']=intro+t['en'][t['en'].index('[FILE]'):]
 assert hashlib.sha256(t['en'].encode()).hexdigest()=='55833bcae8d5f781fd47dbae5b3391f2f360651331a195313f9aba2a7aedf05f'
