Received by direct message on 2026-12-07 14:28 UTC, before this repository existed; filed by the coordinator as sent.

```text
TOS Public Testnet — Cycle Report R1
Epoch 9 | ext-05 (ANODE.TEAM)
Pool: -1:2174fa39657ed2d3533f8f598e834ddc4cf4d1d8cb37aab43295838ab1d25e45

Election 1 (ID 1796515200): Dec 5, 12:00–22:00 UTC.
Pre-election check: masterchain head 62406 → 62418. Operator wallet
balance at onboarding: 9.994580346 TOS.
Local snapshot at 13:43:44 UTC: both services active, zero restarts,
3.4 TiB free disk, validator memory 3.18 GiB.

Stake acceptance: PASS. The local election journal showed
10002.1788215 TOS in the Elector for our pool and election ID.

Handover: PASS. The coordinator confirmed that all 20 validators,
including ext-05, took office on Dec 6 at 00:00 UTC.
Handover key-block ID: PENDING.

RPC read check: PASS. Dec 5, 13:43:44 UTC. 20/20 successful reads,
median 0.8 ms, p95 0.9 ms. Head 117629 → 117672, with no regression.
Coordinated load test: NOT RUN.
Previous stake recovery: not due during this cycle.

Incident: Basechain stalled at block 214975 after the handover.
On ext-05, the genesis signing fence prevented basechain voting.
We applied the coordinator's workaround on Dec 6 at 07:41:55 UTC.
The new fence included both chains, and ext-05 signed basechain votes
in sessions 461 and 462. The team confirmed that basechain block
production resumed at 08:21 UTC.
```
