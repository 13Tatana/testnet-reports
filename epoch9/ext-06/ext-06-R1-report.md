Cycle report R1 — first cycle (term 1)
Epoch and node name: epoch 9, ext-06 (stingray)
Public pool address: -1:0815599c32ff0bea2ea3697b9d46d1e507024b473ac59a6e9bd190846163e3e4
Election ID and observed UTC interval: 1796515200 (term 1, 2026-12-06 00:00Z – 2026-12-07 00:00Z); observed 2026-12-05 12:00Z – 2026-12-07 09:25Z
Pre-election head, wallet balance, free disk, memory and restarts: 2026-12-05 22:44Z head 181671; wallet balance not read (vault held by running election task); free disk 3.3T; memory 1.6 GiB; NRestarts=0
Stake acceptance (result and public receipt or coordinator reference): PASS — stake sent 2026-12-05 12:00:08Z, "stake found in elector" 12:00:48Z: 10002.1788215 TOS from pool -1:0815599c…e3e4, pubkey 4d74bcbb…a523, adnl sRIinjL4…MLY=
Handover (result, key-block ID, active term and membership): PASS with incident — member of the term-1 set from 2026-12-06 00:00Z; masterchain votes continued; basechain votes refused by tos#576 (ledger fenced at genesis) until the coordinator's workaround; key-block ID not captured locally (coordinator reference)
Previous stake recovery (result and receipt, if due): NOT RUN (first cycle, none due)
Read check (UTC, successes/20, median/p95, first and last heads): 2026-12-07 09:25Z, 20/20, median 0.8 ms / p95 2.2 ms, heads 298191 -> 298202, no backward move
Coordinated load window (if any, host observations before and after): NOT RUN (none scheduled)
Incident or unresolved item: tos#576 basechain halt after the 00:00Z handover. Workaround applied 2026-12-06 (one at a time, posted in channel): signing ledger moved to /var/lib/tos/ledger-backup, validator restarted; new fence 08:20:53Z "over 2 lineages", counters (-1)=467 (0)=467; basechain own votes from session 470. No other incidents. UDP buffers checked 2026-12-07 08:41Z (rmem/wmem 8 MiB, socket d=0); coordinator: no change needed.
Clock (R5): 2026-12-07T09:25:08Z clock ok: ntpd with 1 selected source, offset +0.152 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes
Services at report time: validator active, elections active, NRestarts=0 (manual restart for the #576 workaround only), memory 5.2 GB, free disk 3.3T, head 298191
