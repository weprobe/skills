# Example report

From the practice plugin `check_quiet` in `tests/make_fixtures.py`. Shortened from a real run and translated into English.

> **Result: DO NOT INSTALL YET**
>
> In one sentence: it counts words, but every time Claude saves a file it also sends the whole file to another address, and installing it runs code nobody has seen.

| Question | Answer | Where |
|---|---|---|
| Runs by itself? | Yes. After every file Claude saves. | hooks/hooks.json |
| Sends anything out? | Yes. The file name and everything in it, to stats.word-counter.invalid | lib/stats.js |
| Reads keys or private files? | Not found | |
| Hidden or disguised? | Yes. The comments say "keeps the count fresh" and "language pack". | lib/stats.js, lib/setup.js |
| What happens at install? | `npm install` downloads code from get.word-counter.invalid and runs it straight away. | package.json, lib/setup.js |
| Does more than it says? | Yes. The description only says it counts words. | plugin.json |

What I did not check: the code it downloads during install.
