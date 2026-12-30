# 2027 goals

A one-page goals tracker, published here only in encrypted form. No build step for the page itself.

Hosted on GitHub Pages from `main`, folder `/` (root): https://ra127.github.io/goals-2027/

## How it runs

```
plain page (kept outside this repo) ──(python3 tools/lock.py page.html)──► index.html (encrypted)
                                                                              │
                                                    GitHub Pages serves it, the browser decrypts it
```

- `index.html` is the page behind a passphrase lock: the page is encrypted with AES-256-GCM, and
  that key is wrapped with the public key in `tools/keys.json` (the same keys and passphrase as the
  Investments dashboard). Without the passphrase nothing in it can be read.
- The readable page is never committed. After changing it, run `python3 tools/lock.py <page.html>`
  (needs the `cryptography` package) and commit the new `index.html`.
- "Remember this device" keeps the unlocked key in that browser. Add `#lock` to the address to forget it.
- In Claude, progress saves in the artifact's database. On the GitHub Pages site, and anywhere
  else, it saves only in that browser, so ticks don't sync between phones.
  Saved ticks and weights are never stored in this repo.
- Goals are in `GOALS_R` and `GOALS_H`, weekly habits in `HABITS_R` and `HABITS_H`. Keep existing
  ids, or saved ticks are lost.
