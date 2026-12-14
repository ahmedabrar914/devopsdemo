# Secure Artifact Pipeline — integrity gate

A dependency-free Python lab for streaming SHA-256 verification before artifact promotion.

```mermaid
flowchart LR
  Download --> Quarantine
  Quarantine --> Verify
  TrustedDigest --> Verify
  Verify -->|match| EligibleForPromotion
  Verify -->|mismatch| Reject
```

Run with Python 3.11+:
```sh
python verify.py artifact.zip EXPECTED_SHA256
python -m unittest -v
```

Exit codes: 0 verified, 1 mismatch, 2 input or I/O error. The expected digest must come from an independently trusted source; a checksum alone does not establish publisher authenticity. This lab does not download, sign, upload or promote artifacts. Cloud storage, signed manifests and immutable promotion are future extensions.

AI-assisted portfolio implementation.
