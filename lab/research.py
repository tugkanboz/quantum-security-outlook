"""Create a review queue from arXiv or Crossref metadata. Never execute external content."""
import datetime, json
from urllib.error import URLError
from urllib.request import Request
import re
from urllib.request import urlopen
from urllib.parse import urlencode
from xml.etree import ElementTree as ET

def digest(data):
    root=ET.fromstring(data)
    rows=[]
    for entry in root.findall('{*}entry'):
        identifier=entry.findtext('{*}id','').split('/')[-1]
        if not re.fullmatch(r'\d{4}\.\d{4,5}(v\d+)?',identifier):
            continue
        title=' '.join(entry.findtext('{*}title','').split())
        title=re.sub(r'[^\w .,():+/-]','',title)[:220]
        rows.append(f'- {title} — https://arxiv.org/abs/{identifier}')
    if not rows:
        raise ValueError('No valid candidates. Check feed availability.')
    return '\n'.join(rows)

if __name__=='__main__':
    query=urlencode(dict(search_query='cat:cs.CR AND (all:"post-quantum" OR all:"ML-KEM" OR all:"ML-DSA")',
                         sortBy='submittedDate',sortOrder='descending',max_results=15))
    def fetch(url):
        req=Request(url,headers={'User-Agent':'QuantumSecurityOutlook/1.0 (+https://github.com/tugkanboz/quantum-security-outlook)'})
        with urlopen(req,timeout=35) as response:
            return response.read(2000000)

    try:
        content=digest(fetch('https://export.arxiv.org/api/query?'+query))
        source='arXiv'
    except (URLError,TimeoutError,ValueError,ET.ParseError):
        source='Crossref (arXiv unavailable)'
        params=urlencode({'query.title':'post-quantum cryptography','sort':'published',
            'order':'desc','rows':50,'select':'title,DOI','filter':'until-pub-date:'+str(datetime.date.today())})
        records=json.loads(fetch('https://api.crossref.org/works?'+params))['message']['items']
        rows=[]
        for record in records:
            doi=record.get('DOI','')
            title=' '.join(record.get('title',[]))
            if not re.fullmatch(r'10\.\d+/[\w./-]+',doi) or not re.search('post.?quantum|ML-KEM|ML-DSA',title,re.I):
                continue
            title=re.sub(r'[^\w .,():+/-]','',title)[:220]
            rows.append(f'- {title} — https://doi.org/{doi}')
        if not rows:
            raise ValueError('No matching records in either source')
        content='\n'.join(rows[:15])
    print('# Papers for review ·',datetime.date.today())
    print('\nSource:',source,'\n\nReview metadata and claims before citing.\n')
    print(content)
