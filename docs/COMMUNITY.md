# Community contributions

Thanks to everyone studying and extending this project. Notable community work:

## `qerty1111/vfs-monitor` — branch `devin/france-executor`

Author: Богдан Хоменко. A full retarget of the toolkit from
**Uzbekistan → Latvia** to **Russia → France** plus a booking executor.

Upstreamed into `main` here:

- **`target.py`** — central target config. All country/mission/language/centre
  binding lives in one file, selectable with `VFS_TARGET` (presets `lva`, `fra`).
  Replaces the hardcoded `uzb/lva` scattered across modules. The original
  `lva` target is preserved as a preset.
- **`notifier.py`** — fan one message out to three operator channels (Telegram
  via `tg_notifier`, email over SMTP, generic JSON webhook). Every channel is
  optional and silently skipped when unconfigured. Stdlib only, no new deps.

Still on the fork branch (available to merge after a live test with a France
account + RU residential proxies): the executor rewrite in `instant_book.py`
(book the earliest slot inside a client date window, dry-run by default,
`--book` to commit) and the matching VFS API steps in `direct_api.py`
(`vfs_applicants` / `vfs_slots` / `vfs_check_slot` / `vfs_schedule`).

---

Have an improvement or an idea? Open a PR or reach us at **git.webdev.tool@gmail.com**
— all proposals considered.
