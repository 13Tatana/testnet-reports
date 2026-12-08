Epoch and node name: epoch 9 (term 2) / ext-10
Public pool address: -1:57f5fe631bfb6586141a742519f5154240a5d41ec1f6dd5f2185031668a9a415
Election ID and observed UTC interval: 1796601600 | Term 2: 2026-12-07 00:00Z – 2026-12-08 00:00Z | Observed: 2026-12-06 12:00Z – 2026-12-08 12:24Z
Pre-election head, wallet balance, free disk, memory and restarts: head 299370 at 2026-12-07 09:52Z, details below
  - Timestamp: 2026-12-07 09:52Z (before term-3 election window)
  - Head: 299370 | Wallet: omitted (vault held by running election task) | Free disk: 3.5T | Memory: 5.6 GB | NRestarts: 0
Stake acceptance (result and public receipt or coordinator reference): PASS, details below
  - PASS | Term 2 (election 1796601600): sent 2026-12-06 12:00:16Z, confirmed in elector 12:00:56Z (10002.1788215 TOS, pubkey 835fc81e…7532, adnl 9X2PU0tN…bIU=, seen until close 21:59Z)
  - PASS | Term 3 (election 1796688000): sent 2026-12-07 12:00:56Z, confirmed in elector 12:01:36Z (10002.1788215 TOS, adnl qkSoc8/7…Ebs=, seen until close 21:59Z)
Handover (result, key-block ID, active term and membership): PASS, key blocks 270828 and 330485, details below
  - PASS | Term 2 handover: key-block seqno 270828 (2026-12-07 00:00:01Z, root_hash cxayge0QNAf+5ODggQjmMqtVEmSi1xt85RIcmFqiE+0=)
  - PASS | Term 3 handover: key-block seqno 330485 (2026-12-08 00:00:11Z, root_hash avcWvxync/93Lppgrg2tPfWw5TYBeGvIZEQxsnqSrfY=, file_hash eXfHwFZAd0HBAdu79aF1c4P8R5bNWUFUQn2tv60rca8=)
  - Active membership: confirmed active in term 3; own votes verified at 2026-12-08 12:21Z in (-1,8000000000000000) and (0,8000000000000000), catchain 1219
Previous stake recovery (result and receipt, if due): PASS, pool tx A2CsQOVf…W+k=, details below
  - PASS | Term-1 stake recovery requested 2026-12-07 12:00:16Z (10352.591984896 TOS); received from Elector (-1:3333…3333) at 12:00:21Z: 10352.788203896 TOS, pool tx A2CsQOVfuXT4FIgs5I1NSZ+ugWXOb/ISntLGMQXIW+k= (lt 432917000007, mc block 305765, inbound msg yTIE+JBX9xa03yjViSZQ7dSUiiRhK/eZ4I5DeJzHAiY=)
Read check (UTC, successes/20, median/p95, first and last heads): PASS, 20/20 in both runs, details below
  - PASS (term 2, mid-term) | 2026-12-07 09:52Z | 20/20 | median 0.6 ms, p95 1.3 ms | heads 299370 -> 299384 (monotonic)
  - PASS (term 3, after handover) | 2026-12-08 12:24Z | 20/20 | median 0.6 ms, p95 0.8 ms | heads 394358 -> 394381 (monotonic)
Coordinated load window (if any, host observations before and after): NOT RUN (none scheduled)
Incident or unresolved item: none in term 2, details below
  - Incidents: none in term 2.
  - Post-cycle snapshot (2026-12-08 12:24Z): validator & elections active, NRestarts=0, RAM 6.3 GB, disk 3.5T free, head 394357.
  - Unresolved: none.
Clock (check-clock.py at 2026-12-08T12:24:09Z): 2026-12-08T12:24:09Z clock ok: ntpd with 1 selected source, offset -0.034 ms (local minus NTP, limit 100 ms), NTPSynchronized=yes
