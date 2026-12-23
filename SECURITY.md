# Alien Bay vesting security

Security policy for the ABAY vesting preparation repository. No deployed ABAY program is identified by this policy.

## Report a concern

Contact: [a.martinez@pangealabs.ai](mailto:a.martinez@pangealabs.ai)

Use the subject "ABAY vesting security report". Include the affected public component/version, expected versus observed behavior, and existing non-sensitive evidence. Never include passwords, private keys, seed phrases or session tokens. Do not move funds or access another person's accounts to demonstrate a concern.

This contact represents Alien Bay's implementation, not Jupiter, Solana Foundation or the upstream Rewards maintainers.

## Implementation status

ABAY has selected a Rewards-derived candidate, with a local change intended to prevent closing nonrevocable Direct distributions while allocations remain unclaimed. Historical local tests and a same-machine clean build have been completed. These are not an independent audit or verification of a final ABAY deployment. A final ABAY program address and independent-review report have not been announced here. Local evidence does not establish funded on-chain ABAY locks.

The chosen design is immutable vesting only after independent review and final verification. Upgrade authority has not been removed by this repository publication. Immutability prevents later code fixes as well as other replacements; it does not establish code correctness or remove other powers implemented in the code.

## Review and disclosure

Sending a report does not authorize testing production systems, accessing private data or interacting with funds. No bounty, payment commitment or guaranteed response deadline is announced. Claims about fixes, audits and deployed controls require version-specific evidence. Acknowledgment does not confirm a finding is validated or fixed.
