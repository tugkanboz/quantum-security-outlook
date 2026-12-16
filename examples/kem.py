from cryptography.hazmat.primitives.asymmetric.mlkem import MLKEM768PrivateKey

recipient = MLKEM768PrivateKey.generate()
shared, ciphertext = recipient.public_key().encapsulate()
if shared != recipient.decapsulate(ciphertext):
    raise ValueError("Key mismatch")
print("ML-KEM-768 round trip passed")
