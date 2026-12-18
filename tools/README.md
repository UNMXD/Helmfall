# Tools

Paths inside the scripts point at the old workspace (/home/claude/m); adjust them to wherever the repo is cloned.

- `test/mkeng.sh`: builds `eng_mage.js` (js/engine.js + `module.exports=HELMFALL;`) for node tests.
- `test/terr.py`: opens the game in headless Chromium (serve the repo on :8766 first: `python3 -m http.server 8766`) and prints page errors (expects `[]`).
- `test/pzm.js pz_new.json`: checks every puzzle is solvable (prints solutions). Puzzle pieces: `[square, type, color, pinned?]`.
- `test/bal.js ENGINE N`: bot-vs-bot balance run (wins, draws, median length).
- `test/mstat.js ENGINE N`: per-game stats (older Mage-pull stats; adapt as needed).
- `voice/fx.py`: voice-line processing (level, pitch 0.9, short dark reverb, mp3 64k). Use `process(input_wav, name)`.
- `art/`: art helper scripts.
