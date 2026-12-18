# Music

- `title-song.mp3`: title screen song.
- `end-theme.mp3`: "The Empress Has Fallen", plays when a game ends.

## In-game layers (`layers/`, live)
- `gameplay-1` from the start; `gameplay-2` joins at a random early move (2-6); `gameplay-3` joins at move 10.
- From move 20 (the collapse) layer 3 finishes its loop, then 3 drops and `gameplay-4` + `gameplay-4b` (double-track) + `gameplay-5` come in on the loop line.
- All loops are 25.6 s. Logic: musicTick() in js/game.js. Mix levels: MUSIC_GAIN.

## Recording more layers
Drop the guitar layers here. Rules so they loop together:
- Same tempo, same key, exactly the same length (e.g. 16 bars).
- Start right on the downbeat, no silence at the front; end exactly on the bar line.
- WAV is fine to send; they get converted to smaller files for the game.

Planned layers: `layer1-calm`, `layer2-tension` (collapse countdown), `layer3-war` (after the collapse).
