# Music

- `title-song.mp3`: title screen song.
- `end-theme.mp3`: "The Empress Has Fallen", plays when a game ends.

## In-game layers (`layers/`, live): strings
- `strings-1` (tremolo) from the start; `strings-2` (cello staccato) at move 10; `strings-3` (legato) at move 15.
- From move 20 (the collapse), `strings-4`, `-5`, `-6` come in together on the next loop line. All loops are 24 s.
- Logic: musicTick() in js/game.js. Mix levels: MUSIC_GAIN. The earlier guitar loops are kept in `guitar-v1/` (not loaded).

## Recording more layers
Drop the guitar layers here. Rules so they loop together:
- Same tempo, same key, exactly the same length (e.g. 16 bars).
- Start right on the downbeat, no silence at the front; end exactly on the bar line.
- WAV is fine to send; they get converted to smaller files for the game.

Planned layers: `layer1-calm`, `layer2-tension` (collapse countdown), `layer3-war` (after the collapse).
