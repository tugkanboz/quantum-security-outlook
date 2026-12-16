"""Run on Linux with Python 3.11+ and cryptography 50. Output JSON to stdout."""
import json, resource, platform, statistics, sys, time, subprocess
import cryptography
from cryptography.hazmat.primitives.asymmetric import mlkem, mldsa, x25519, ed25519
from cryptography.hazmat.backends.openssl.backend import backend

names = ['X25519','ML-KEM-768','Ed25519','ML-DSA-65']
def measure(name):
    a,b,c,d = names
    if name == a:
        key = x25519.X25519PrivateKey.generate()
        peer = x25519.X25519PrivateKey.generate()
        p,q = key.public_key(),peer.public_key()
        def run():
            if key.exchange(q) != peer.exchange(p):
                raise ValueError('exchange failed')
    elif name == b:
        key = mlkem.MLKEM768PrivateKey.generate()
        p = key.public_key()
        def run():
            secret, ct = p.encapsulate()
            if key.decapsulate(ct) != secret:
                raise ValueError('KEM failed')
    else:
        key = (ed25519.Ed25519PrivateKey if name == c else mldsa.MLDSA65PrivateKey).generate()
        p = key.public_key()
        msg = b'x' * 128
        def run():
            p.verify(key.sign(msg),msg)
    for _ in range(40):
        run()
    wall,cpu = [],[]
    for _ in range(31):
        w,t = time.perf_counter_ns(),time.process_time_ns()
        for _ in range(100):
            run()
        cpu.append((time.process_time_ns()-t)/100000)
        wall.append((time.perf_counter_ns()-w)/100000)
    return dict(name=name,median_us=round(statistics.median(wall),2),
                p95_batch_us=round(sorted(wall)[29],2),cpu_us=round(statistics.median(cpu),2),
                process_peak_MiB=round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,2))

if __name__ == '__main__':
    if len(sys.argv)>1:
        print(json.dumps(measure(sys.argv[1])))
    else:
        rows=[json.loads(subprocess.check_output([sys.executable,__file__,name])) for name in names]
        print(json.dumps(dict(python=platform.python_version(),arch=platform.machine(),
            provider=backend.openssl_version_text(),cryptography=cryptography.__version__,rows=rows),indent=2))
