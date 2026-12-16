package main

import (
    "crypto/mlkem"
    "crypto/subtle"
    "fmt"
)

func main() {
    recipient, err := mlkem.GenerateKey768()
    if err != nil { panic(err) }
    shared, ct := recipient.EncapsulationKey().Encapsulate()
    other, err := recipient.Decapsulate(ct)
    if err != nil || subtle.ConstantTimeCompare(shared, other) != 1 {
        panic("Key mismatch")
    }
    fmt.Println("ML-KEM-768 round trip passed")
}
