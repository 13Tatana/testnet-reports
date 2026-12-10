Epoch and node name: epoch 9, ext-20 (term 5)

Public pool address: -1:7c3228a41cef5e4a5f8b3ac87ebf4ba880e89574a34d719848fa4a89a4ac6aed

Election ID and observed UTC interval: 1796860800; election December 9, 2026, 12:00–22:00 UTC; term 5 from December 10 00:00 UTC to December 11 00:00 UTC. Preliminary report based on observations through December 10 at 23:15:01 UTC.

Pre-election head, wallet balance, free disk, memory and restarts: PENDING. Immediate pre-election snapshot unavailable. December 10 at 10:22:38 UTC: MC head 670256. December 10 at 23:15:01 UTC: 527 GiB free disk, 48 GiB available memory, both services active, zero automatic validator restarts.

Stake acceptance (result and public receipt or coordinator reference): PASS by coordinator confirmation. Election 5 closed with 18 of 20 validators elected, including ext-20. Exact stake transaction receipt remains pending verification.

Handover (result, key-block ID, active term and membership): PASS. Term 5 masterchain key block 606551 at 2026-12-10 00:00:01 UTC, root hash QYCOB3W3BHNz1pEZS/PyNRyThPKXK1TyUsMmat7AvUg=. ext-20 membership confirmed by the coordinator. Term-6 handover verification pending.

Previous stake recovery (result and receipt, if due): PENDING. Exact term-4 recovery transaction requires coordinator verification.

Read check (UTC, successes/20, median/p95, first and last heads): PENDING. Single successful RPC observation on December 10 at 10:22:38 UTC, MC head 670256. Automated pre/post-handover RPC checks scheduled for December 10 at 23:55 UTC and December 11 at 00:05 UTC. Results will be added when available.

Coordinated load window (if any, host observations before and after): NOT RUN. No scheduled coordinated load window recorded for this term.

Incident or unresolved item: The documented network-path issue persisted during term 5. The coordinator reported 164 missed leader slots out of 168 during the first 20 minutes and 156 out of 162 between 10:40 and 10:58 UTC. Application logs showed repeated QUIC handshake timeouts, connection closures and stream size limit errors.

Both validator and elections services remained active during retained observations. The validator process remained unchanged, with zero automatic restarts. No experimental configuration changes or restarts were performed. Technical observations have been documented with the coordinator.

Clock (check-clock.py line and its UTC time): 2026-12-10 23:15:01 UTC: clock ok: ntpd with 1 selected source, offset +2.655 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes.
