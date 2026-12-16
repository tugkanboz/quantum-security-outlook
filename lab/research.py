"""Create a review queue from arXiv metadata. Never execute external content."""
import datetime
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
    with urlopen('https://export.arxiv.org/api/query?'+query,timeout=45) as response:
        content=digest(response.read(2000000))
    print('# Papers for review ·',datetime.date.today())
    print('\nUnreviewed preprints. Verify claims before citing.\n')
    print(content)
