import java.security.KeyPairGenerator;
import java.security.MessageDigest;
import javax.crypto.KEM;

class Kem {
    public static void main(String[] args) throws Exception {
        var pair = KeyPairGenerator.getInstance("ML-KEM-768").generateKeyPair();
        var kem = KEM.getInstance("ML-KEM");
        var sent = kem.newEncapsulator(pair.getPublic()).encapsulate();
        var received = kem.newDecapsulator(pair.getPrivate()).decapsulate(sent.encapsulation());
        if (!MessageDigest.isEqual(sent.key().getEncoded(), received.getEncoded()))
            throw new IllegalStateException("Key mismatch");
        System.out.println("ML-KEM-768 round trip passed");
    }
}
