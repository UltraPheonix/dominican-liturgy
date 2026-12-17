# Pieces of the 1924 Breviary (pdf pages A-B) that are in none of the given built days: python3 tools/check/coverage54.py A B DAYFILES...
# What it prints should be only rubrics, psalms read with a slip, and cues ("ut in Laudibus").
import sys,json,re,os,unicodedata; sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'office/b24'))
import sancti24 as Z
def n(t): return re.sub(r'[^a-z]','',''.join(c for c in unicodedata.normalize('NFD',re.sub(r'<[^>]*>','',t).lower().replace('æ','ae').replace('œ','oe')) if not unicodedata.combining(c)))
a,b=int(sys.argv[1]),int(sys.argv[2]); T=''
for f in sys.argv[3:]:
    d=json.load(open(f)); T+='|'.join(n(x) for x in d['b'].values())+'|'.join(n(x) for x in d['k'].values())
PSK='|'.join(n(' '.join(r.get('verses',[]))) for r in Z.PS.values())
OK=re.compile(r'^(Pater noster|AD |IN |FERIA|Totum|Semid|Duplex|pag|Dóminus vobísc|Benedicámus D|ut in|ut supra|Psalm|Secúndum|Cap\.|Hymnus |Capitulum |Glória|Orémus)')
for x in Z.blocks(a,b):
    for sg in re.split(r'(?<![A-Za-z])(?:V|R|W|X|Ant)\.? (?:[ijvx]+\. )?|—|\*|¶ ?|℣\.|℟\.|†',x['t']):
        sg=re.sub(r'^\s*(Ad (Benedictus|Magnif\w*\.?|Nunc dimittis|Memoriam de Cruce)( vel ad Memoriam( in \w+ \w+)?)?|Super Psalmos( sola)?|Invitatorium|Ante Laudes)\s*','',sg).strip()
        t=n(sg)
        if len(t)<14 or OK.match(sg): continue
        if t[:22] in T and t[-12:] in T or t[:20] in PSK: continue
        print(x['pg'],sg[:110])
