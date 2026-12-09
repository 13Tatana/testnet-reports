Epoch and node name: epoch 9, ext-20 (term 1)

Public pool address: -1:7c3228a41cef5e4a5f8b3ac87ebf4ba880e89574a34d719848fa4a89a4ac6aed

Election ID and observed UTC interval: 1796515200; election December 5, 2026, 12:00–22:00 UTC; term 1 from December 6 00:00 UTC to December 7 00:00 UTC.

Pre-election head, wallet balance, free disk, memory and restarts: December 5 around 04:19 UTC: MC head 38388, free disk approximately 577 GiB, validator memory 1.32 GiB, automatic restarts 0. Onboarding at 04:58 UTC: operator wallet balance 9.994596546 TOS. Immediate pre-election snapshot unavailable.

Stake acceptance (result and public receipt or coordinator reference): PASS. December 5 around 13:51 UTC: local election log confirmed 10002.1788215 TOS in the Elector for election 1796515200. Coordinator confirmed all 20 pools staked.

Handover (result, key-block ID, active term and membership): PASS. Term 1 key block 189446, root hash +GAB8noaHMWMpQ6J3nqaD3GAk/e8r3+NolTv0FRYeQM=, December 6 00:00:00 UTC, coordinator reference. Pool elected.

Previous stake recovery (result and receipt, if due): NOT RUN. First stake recovery was not due in this term.

Read check (UTC, successes/20, median/p95, first and last heads): December 5 13:54:13 UTC, 20/20, median 0.71 ms, p95 0.78 ms, heads 118882 -> 118921. Formal post-handover benchmark unavailable.

Coordinated load window (if any, host observations before and after): NOT RUN. No retained evidence of a scheduled performance window.

Incident or unresolved item: Network-wide basechain signing fence issue, tosnetwork/tos issue 576. Coordinator-authorized validator restart at December 6 05:13:42 UTC did not resolve the issue. Coordinator-authorized re-fence at 05:56:08 UTC, with the old signing ledger preserved. New fence observed at 05:57:40 UTC, MC block 216595. Local signing on both chains confirmed at 06:11:08 UTC. Two manual validator restarts; elections service remained running.

Clock (check-clock.py line and its UTC time): December 6 17:29 UTC: clock ok: ntpd with 1 selected source, offset +6.944 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes. Current report-time clock check: PENDING.
