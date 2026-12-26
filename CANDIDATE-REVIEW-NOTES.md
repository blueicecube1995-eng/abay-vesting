# ABAY Vesting — identity-aligned candidate for offline review

Local review material, not an approved release, deployment or audit certificate.
The program ID is A8MYMvzoJ1WK3MapLCDjev3ftccBwyVfwy4tRZhQbEdG.
It is a program identity, NOT an ABAY token mint. No network state was queried.

## Provenance and integrity

`source/` preserves all 334 files from the candidate's recorded final manifest,
including the IDL, generated Rust/TypeScript clients, unit and integration tests,
lockfiles and MIT license. Historical source origin is solana-foundation/rewards
commit 1324ccb19e2307c7f08d2fa81e51fe8c6a053842, with ABAY modifications.
No upstream affiliation, maintenance commitment or endorsement is implied.
Upstream README, audit materials and runbooks are retained as source context;
their deployment instructions are NOT ABAY authorization and historical audits
do NOT establish that this modified candidate has been independently audited.

`artifact/rewards_program.so` is the previously tested 149888-byte binary.
`evidence/` contains the previously recorded verification report and exact logs.
Packaging rechecks their hashes; it does not rerun or independently validate the
316 unit and 225 LiteSVM test results. Those were local tests with fictitious
accounts, not Mainnet/Devnet transactions. No private key or dependency cache is
included. Filename exclusions and a fixed manifest are not a comprehensive
secret-detection audit. Review material before any external publication.

## Open metadata blocker

The binary and program/src/lib.rs still embed source_code pointing at public
commit f6d7bf0d3c1ec74c0301d17b05c205d5deee59d1, which contains the OLDER source
snapshot with upstream identity. That link does NOT identify this candidate.
This bundle establishes a local source/binary/evidence mapping only; it does
not fix that public provenance discrepancy or prove binary reproducibility.
Publish the exact candidate, resolve the embedded link without a circular
commit-reference assumption, then rebuild and rerun the affected checks if
source/security metadata changes. Do not relabel the existing binary as fixed.

## Verification

Use a trusted copy of verify_bundle.py and an independently communicated archive
SHA-256: `python3 verify_bundle.py ARCHIVE.zip --sha256 EXPECTED_SHA256`.
The script reads the ZIP without extraction and validates membership, file hashes,
historical source manifest, binary and evidence logs. It does not build, sign,
connect to RPC or read a wallet. Checksums detect differing bytes; they do not
authenticate an untrusted publisher or certify contract safety.

## Remaining gates

- Exact public source mapping and final metadata/build verification.
- Independent review of this identity-aligned source, clients and binary.
- Durable custody/backup decision (the private key is outside this bundle).
- Separate authorization for any deployment, irreversible authority removal or funding.

The immutable-vesting architecture is a selected plan, not a completed on-chain
action. Keep the current candidate unchanged while reviewing this bundle.
