import { generateKeyPairSync, encapsulate, decapsulate, timingSafeEqual } from 'node:crypto';
const { publicKey, privateKey } = generateKeyPairSync('ml-kem-768');
const { sharedKey, ciphertext } = encapsulate(publicKey);
if (!timingSafeEqual(sharedKey, decapsulate(privateKey, ciphertext))) throw Error('Key mismatch');
console.log('ML-KEM-768 round trip passed');
