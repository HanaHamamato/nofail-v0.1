# nofail

stops your discord.py slash commands from failing with "The application did not respond"

discord only waits 3 seconds for a reply. if your command is slow, nofail tells discord to wait. if it crashes, the user gets a short message and you get the error in your console.

## install

```
pip install git+https://github.com/HanaHamamato/nofail-v0.1
```

## use

```python
import asyncio
import nofail

nofail.protect(bot)

@bot.tree.command()
async def slow(interaction):
    await asyncio.sleep(5)
    await nofail.reply(interaction, "done")
```

use `nofail.reply` instead of `interaction.response.send_message`. it works before and after the wait.

you can change the wait time and the crash message:

```python
nofail.protect(bot, wait=1.5, message="oops, try again")
```

## good to know

- works with slash commands and right click commands
- buttons aren't covered yet
- crash messages don't cover hybrid commands
- if you have your own `bot.tree.on_error`, set it after `protect` or it gets replaced
- popup forms (modals) need to open right away
- slow private replies show a public "thinking..." for a moment first
- `time.sleep` and `requests` freeze the whole bot and nofail can't fix that. use `asyncio.sleep` and `aiohttp`

## try the example

put your bot token in an environment variable called `TOKEN`, then:

```
pip install .
python examples/bot.py
```

## tests

```
python -m unittest discover tests
```

## license

MIT
