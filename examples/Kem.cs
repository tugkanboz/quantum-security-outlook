#pragma warning disable SYSLIB5006
using System;
using System.Security.Cryptography;

if (!MLKem.IsSupported) throw new PlatformNotSupportedException("ML-KEM provider required");
using var recipient = MLKem.GenerateKey(MLKemAlgorithm.MLKem768);
byte[] ciphertext = new byte[1088], shared = new byte[32];
recipient.Encapsulate(ciphertext, shared);
byte[] received = recipient.Decapsulate(ciphertext);
if (!CryptographicOperations.FixedTimeEquals(shared, received))
    throw new CryptographicException("Key mismatch");
CryptographicOperations.ZeroMemory(shared);
CryptographicOperations.ZeroMemory(received);
Console.WriteLine("ML-KEM-768 round trip passed");
