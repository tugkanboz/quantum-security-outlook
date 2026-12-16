"""Ephemeral keys and loopback TLS only. No external target configuration."""
import os, socket, subprocess, tempfile, time, unittest
from pathlib import Path
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric import mlkem, mldsa
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

class Keys(unittest.TestCase):
    def test_modified_encapsulation(self):
        k = mlkem.MLKEM768PrivateKey.generate()
        s,c = k.public_key().encapsulate()
        self.assertEqual(s,k.decapsulate(c))
        self.assertNotEqual(s,k.decapsulate(bytes([c[0]^1])+c[1:]))
        with self.assertRaises(ValueError):
            k.decapsulate(c[:-1])

    def test_release_rotation(self):
        old,new = [mldsa.MLDSA65PrivateKey.generate() for _ in range(2)]
        msg = b'release-7'
        sig = new.sign(msg)
        verifier = new.public_key()
        verifier.verify(sig,msg)
        for signature,data in [(old.sign(msg),msg),(sig,msg+b'!')]:
            with self.assertRaises(InvalidSignature):
                verifier.verify(signature,data)

    def test_envelope(self):
        from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        from cryptography.hazmat.primitives.hashes import SHA256
        from cryptography.exceptions import InvalidTag
        key = mlkem.MLKEM768PrivateKey.generate()
        secret, ct = key.public_key().encapsulate()
        def derive(s):
            return AESGCM(HKDF(algorithm=SHA256(),length=32,salt=None,info=b'lab-v1').derive(s))
        iv = os.urandom(12)
        data = derive(secret).encrypt(iv,b'fixture',ct)
        receiver = derive(key.decapsulate(ct))
        self.assertEqual(receiver.decrypt(iv,data,ct),b'fixture')
        with self.assertRaises(InvalidTag):
            receiver.decrypt(iv,data,ct+b'!')

class TLS(unittest.TestCase):
    def connect(self, groups, host='localhost', server='X25519MLKEM768'):
        with tempfile.TemporaryDirectory() as d:
            cert,key = str(Path(d)/'cert.pem'),str(Path(d)/'key.pem')
            subprocess.run(['openssl','req','-new','-x509','-nodes','-newkey','ec',
                '-pkeyopt','ec_paramgen_curve:P-256','-subj','/CN=localhost','-days','1',
                '-addext','subjectAltName=DNS:localhost','-out',cert,'-keyout',key],
                check=True,capture_output=True)
            with socket.socket() as sock:
                sock.bind(('127.0.0.1',0))
                addr = '127.0.0.1:'+str(sock.getsockname()[1])
            with subprocess.Popen(['openssl','s_server','-accept',addr,'-cert',cert,'-key',key,
                    '-tls1_3','-groups',server,'-www'],stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL) as proc:
                try:
                    for _ in range(60):
                        result = subprocess.run(['openssl','s_client','-connect',addr,'-CAfile',cert,
                            '-verify_hostname',host,'-verify_return_error','-tls1_3','-groups',groups],
                            input='GET / HTTP/1.0\r\n\r\n',text=True,capture_output=True,timeout=5)
                        output = result.stdout+result.stderr
                        if 'Connection refused' not in output:
                            return result.returncode,output
                        time.sleep(.05)
                    self.fail('Local TLS fixture unavailable')
                finally:
                    proc.terminate()

    def test_hybrid(self):
        code,log = self.connect('X25519MLKEM768')
        self.assertEqual(code,0)
        self.assertRegex(log,r'(?i)(negotiated TLS1.3 group|temp key): X25519MLKEM768')

    def test_wrong_identity(self):
        code,log = self.connect('X25519MLKEM768','wrong.invalid')
        self.assertNotEqual(code,0)
        self.assertIn('hostname mismatch',log)

    def test_strict(self):
        code,log = self.connect('X25519')
        self.assertNotEqual(code,0)
        self.assertIn('handshake failure',log)

    def test_explicit_compatibility(self):
        code,log = self.connect('X25519',server='X25519MLKEM768:X25519')
        self.assertEqual(code,0)
        self.assertRegex(log,r'(?i)(negotiated TLS1.3 group|temp key): X25519\b')

class Budget(unittest.TestCase):
    def test_regression(self):
        from check_budget import regressions
        self.assertEqual(regressions({'fixture':10},{'fixture':15}),[])
        self.assertEqual(regressions({'fixture':10},{'fixture':16}),['fixture'])

class Research(unittest.TestCase):
    def test_feed(self):
        from research import digest
        sample=b'<feed xmlns="http://www.w3.org/2005/Atom"><entry><id>http://arxiv.org/abs/2505.15917v2</id><title>Example</title></entry></feed>'
        self.assertIn('https://arxiv.org/abs/2505.15917v2',digest(sample))
        with self.assertRaises(ValueError):
            digest(b'<feed/>')
