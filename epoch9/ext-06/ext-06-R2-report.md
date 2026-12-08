Cycle report R2 — cycle 2 (term 2) and first stake recovery
Epoch and node name: epoch 9, ext-06 (stingray)
Public pool address: -1:0815599c32ff0bea2ea3697b9d46d1e507024b473ac59a6e9bd190846163e3e4
Election ID and observed UTC interval: 1796601600 (term 2, 2026-12-07 00:00Z – 2026-12-08 00:00Z); observed 2026-12-06 17:42Z – 2026-12-08 08:24Z
Pre-election head, wallet balance, free disk, memory and restarts: 2026-12-07 09:25Z (term 2, before the term-3 window): head 298191; wallet balance omitted (vault held by election task); free disk 3.3T; memory 5.2 GB; NRestarts=0
Stake acceptance (result and public receipt or coordinator reference): PASS — election 1796601600: "stake found in elector" 10002.1788215 TOS from pool -1:0815599c…e3e4, pubkey 4d74bcbb…a523, adnl HljPgB79…usc= (seen 2026-12-06 17:42Z – 21:59Z). Next: election 1796688000, stake sent 2026-12-07 12:00:48Z, found in elector 12:01:28Z, 10002.1788215 TOS, adnl IsH52BNU…KHA= (seen until window close 21:59Z)
Handover (result, key-block ID, active term and membership): PASS — member of the term-2 set from 2026-12-07 00:00Z (coordinator samples 04:00 and 08:00: 600/600) and of the term-3 set (17 elected) from 2026-12-08 00:00Z (own masterchain votes 2026-12-08 08:24Z, catchain 1162); key-block ID not captured locally (coordinator reference)
Previous stake recovery (result and receipt, if due): PASS — term-1 stake recovery requested 2026-12-07 12:00:08Z (recover_amount 10352.591984896 TOS, matches coordinator's compute_returned_stake 10,352.592); received from the Elector -1:3333…3333 at 12:00:13Z, 10,352.7882 TOS, pool tx 9oFJAOjTGL86RxYabb5L1+SpLgPJBgjgkDnCu1SsURg= (lt 432908000011, inbound msg ccL8bfiHBkm66R53VWH4Yz6srGa3fgpueuRw/idDkic=)
Read check (UTC, successes/20, median/p95, first and last heads): 2026-12-07 09:25Z: 20/20, median 0.8 ms / p95 2.2 ms, heads 298191 -> 298202; 2026-12-08 08:24Z (after the term-3 handover): 20/20, median 0.8 ms / p95 3.0 ms, heads 375739 -> 375766; no backward move
Coordinated load window (if any, host observations before and after): NOT RUN (none scheduled)
Incident or unresolved item: none. UDP buffers checked 2026-12-07 08:41Z (rmem/wmem 8 MiB, socket 31001 d=0, 60 s RcvbufErrors +0 / SndbufErrors +15); coordinator: no change, no restart.
Clock (R5): 2026-12-08T08:24:20Z clock ok: ntpd with 1 selected source, offset -0.652 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes
Services at report time: validator active, elections active, NRestarts=0, memory 5.4 GB, free disk 3.3T, head 375738
