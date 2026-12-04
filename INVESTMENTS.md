# Investments dashboard

A private, passphrase-locked dashboard served by GitHub Pages from `docs/`.

- `docs/setup.html`: one-time page that creates the lock in your browser. Paste its output into `docs/keys.json`.
- `docs/index.html`: the dashboard. Asks for the passphrase (LastPass can fill it), with a "Remember this Mac" option.
- `docs/data.enc.json`: the week's data, encrypted. Plain data never goes in this repo.
- `tools/build.py`: encrypts `data/*.json` with the public key in `keys.json`. It needs no secret.

How the lock works: a fresh AES-256-GCM key encrypts each week's data, and that key is wrapped with an RSA-OAEP public key. The matching private key sits in `keys.json`, encrypted with a key derived from your passphrase (PBKDF2-SHA256, 600,000 rounds). A Mac you trust keeps the unlocked key in the browser as a non-extractable key; **Lock** removes it.

Information only, not financial advice.
