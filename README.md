# 2027 goals

A one-page goals tracker, published here only in encrypted form. No build step for the page itself.

Hosted on GitHub Pages from `main`, folder `/` (root): https://ra127.github.io/goals-2027/

## How it runs

```
plain page (kept outside this repo) ──(python3 tools/lock.py page.html)──► index.html (encrypted, on main)
                                                                               │  GitHub Pages serves it
                                                                               ▼
                                     browser: passphrase ► goals key ► decrypts the page
                                                                               │  each tick, via the GitHub API
                                                                               ▼
                                          "data" branch: data.enc.json (ticks, encrypted)
                                                         access.json   (encrypted access key + second passphrase)
```

- **Keys.** The goals page has its own key pair (`tools/goals-keys.json`). Its private key opens with
  the Investments passphrase (through `tools/keys.json`, the Investments public key), or with a second
  passphrase that opens only this page. Without a passphrase nothing here can be read.
- **Syncing.** Ticks are encrypted in the browser and saved to `data.enc.json` on the `data` branch, so
  saving never rebuilds the site. Every save sends the file's last version, so two phones ticking at the
  same time don't overwrite each other. Pages reload the latest ticks when opened, when brought back to
  the front, and every minute.
- **Setup, once.** Open the site with `#setup` at the end of the address and unlock with the Investments
  passphrase. Paste a fine-grained GitHub access key (only this repo, Contents: read and write) and choose
  the second passphrase. Both are saved encrypted in `access.json`. Do the same to renew the key; leave
  the second passphrase empty to keep it.
- Ticks made earlier in a browser are added to the shared ones the first time it syncs.
- In Claude, the artifact saves progress in its own database instead; it doesn't sync with this site.
- "Remember this device" keeps the unlocked key in that browser. Add `#lock` to the address to forget it.
- The readable page is never committed. After changing it, run `python3 tools/lock.py <page.html>`
  (needs the `cryptography` package) and commit the new `index.html`. Don't rerun
  `tools/make_goals_keys.py`: new keys can't read the saved ticks.
- Goals are in `GOALS_R` and `GOALS_H`, weekly habits in `HABITS_R` and `HABITS_H`. Keep existing
  ids, or saved ticks are lost.
