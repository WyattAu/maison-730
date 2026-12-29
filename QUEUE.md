# Work queue

Background and follow-up work items, one per block. A session starts by
reading this file, then takes the first unblocked row (docs/23 E4).

Format per item: title, inputs (files and facts), done-means, and the
unblock condition if it is blocked.

## Open

| Q6 | Restore git SSH access to services01 (the id_ed25519_forgejo key is no longer authorised: Permission denied publickey on 192.168.0.136:2222) | owner adds the key in Forgejo user settings, or re-points the ssh alias | git ls-remote forgejo lists refs | owner action on the forge |

| # | Item | Inputs | Done means | Blocked on |
|---|---|---|---|---|
| Q1 | Count one Thursday late night (night yield) | docs/pre-registrations/2026-12-23-night-yield.md | orders + ticket recorded as an observation set; A-14 re-rated | a trading unit |
| Q2 | Licensing pre-app meeting | docs/07 Gate 1 script; docs/15 licence ladder | officer's position recorded; prior replaced | lease enquiry answered |
| Q3 | Nine jurisdiction matrices | maison730/jurisdictions.py | DONE 2026-12-26: all 9 markets verified including per-city late-hours for IE (SEO), DE (Sperrzeit abolished), NL (fastfood 01:00/02:00), FR (food unrestricted), ES (regional) | - |
| Q4 | Branch protection on main | Forgejo API (ops notes) | DONE 2026-12-24: main requires the check context; owner whitelisted for direct pushes | - |
| Q5 | Publish: push the pending commits | git status | DONE 2026-12-24: push-verified on Forgejo and GitHub mirror in sync | - |
