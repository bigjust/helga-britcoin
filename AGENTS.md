# Helga Britcoin

`helga-britcoin` is a Helga chat-bot plugin that implements a joke cryptocurrency called "britcoin" using a simple blockchain stored in MongoDB.

## Project basics

- Single-file plugin: `helga_britcoin.py`
- Tests: `test_britcoin.py`
- Packaging: `setup.py` with `helga_plugins` entry point `britcoin = helga_britcoin:BritCoinPlugin`
- License: GPLv3
- Depends on `humanize`, `pymongo`, and Helga core.

## Architecture

- `BritBlock` / `BritChain` implement the blockchain.
- `BritChain` loads/persists blocks in `db.britcoin` on startup.
- `BritCoinPlugin(Command)`:
  - `preprocess()` mines every non-command message.
  - `run()` handles `!britcoin stats|send|balance|balances`.

## Important quirks

- Ported to Python 3.8+ and Helga 2.x.
- Block hashing now uses UTF-8 encoding and canonical JSON serialization so dict key order does not affect hashes.
- MongoDB must be reachable via `helga.db.db` (configured by Helga's `DATABASE` setting).
- The `send` subcommand is not implemented (returns a placeholder).

## Common commands

```bash
# Install in editable mode
pip install -e .

# Run tests
pytest

# Run Helga with CLI backend for manual testing
helga --settings cli_settings.py
```

## Settings

- `BRITCOIN_DIFFICULTY` — number of leading zeros required to mine a block (default 2).
- `BRITCOIN_INITIAL_DATA` — genesis block payload.
- `IGNORED` — nicks whose messages do not mine blocks.
- `COMMAND_PREFIX_CHAR` — prefix for commands (default `!`).
