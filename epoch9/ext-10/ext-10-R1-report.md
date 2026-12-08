Epoch and node name: epoch 9 (term 1) / ext-10
Public pool address: -1:57f5fe631bfb6586141a742519f5154240a5d41ec1f6dd5f2185031668a9a415
Election ID and observed UTC interval: 1796515200 | Term 1: 2026-12-06 00:00Z – 2026-12-07 00:00Z | Observed: 2026-12-05 12:00Z – 2026-12-07 09:52Z
Pre-election head, wallet balance, free disk, memory and restarts: head 181910 at 2026-12-05 22:46Z, details below
  - Timestamp: 2026-12-05 22:46Z
  - Head: 181910 | Wallet: 9.994492016 TOS (at onboarding, 2026-12-05) | Free disk: 3.6T | Memory: 3.3 GB | NRestarts: 0
Stake acceptance (result and public receipt or coordinator reference): PASS, details below
  - PASS (10002.1788215 TOS sent 2026-12-05 12:00:16Z, confirmed in elector at 12:00:56Z; pubkey 835fc81e…7532, adnl FMI7Z61K…gUU=)
Handover (result, key-block ID, active term and membership): PASS with incident (tos#576), key block 189446, details below
  - PASS (Active in term-1 set since 2026-12-06 00:00Z; term-1 key block seqno 189446, 2026-12-06 00:00:00Z, root_hash +GAB8noaHMWMpQ6J3nqaD3GAk/e8r3+NolTv0FRYeQM= (coordinator reference); basechain votes affected by tos#576 until fix)
Previous stake recovery (result and receipt, if due): NOT RUN (first cycle, nothing due)
Read check (UTC, successes/20, median/p95, first and last heads): PASS, 20/20, details below
  - PASS | 2026-12-07 09:52Z | 20/20 | median 0.6 ms, p95 1.3 ms | heads 299370 -> 299384 (monotonic)
Coordinated load window (if any, host observations before and after): NOT RUN (not scheduled)
Incident or unresolved item: tos#576 basechain stall, resolved, details below
  - Resolved: tos#576 basechain stall after 00:00Z handover (fence 2026-12-05 23:56:40Z "over 1 lineages"). Applied team workaround at 2026-12-06 08:37Z (backed up ledger to /var/lib/tos/ledger-backup + validator restart -> new fence 08:39:57Z "over 2 lineages", basechain votes resumed from session 475).
  - Post-cycle snapshot (2026-12-07 09:52Z): validator & elections active, NRestarts=0, RAM 5.6 GB, disk 3.5T free, head 299370, active votes in (-1) and (0).
  - Unresolved: none.
Clock (check-clock.py at 2026-12-07T09:52:08Z): clock ok: ntpd with 1 selected source, offset -0.237 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes
