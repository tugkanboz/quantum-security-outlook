"""Optional gate using a baseline from the same runner class."""
import json,sys

def read(path):
    with open(path) as f:
        return {row['name']:row['median_us'] for row in json.load(f)['rows']}

def regressions(base,current,factor=1.5):
    if not base or set(base)!=set(current):
        raise ValueError('benchmark sets differ or empty')
    return [k for k in base if current[k]>base[k]*factor]

if __name__=='__main__':
    failures=regressions(read(sys.argv[1]),read(sys.argv[2]))
    if failures:
        sys.exit('Median latency budget exceeded: '+', '.join(failures))
