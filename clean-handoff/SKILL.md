---
name: clean-handoff
description: Writes a handoff note so the next session, another AI or a colleague can continue long work without the chat. Separates current state, decisions, what is left, what was checked and what was not. Use when someone says "hand this off", "I'll continue tomorrow", "write up where we are", "세션 넘겨", "이어서 할 수 있게 정리해 줘", or when a session is getting long and work is unfinished.
---

# Clean handoff

The reader has the files but not this conversation. A wrong line here costs more than a missing one, because the next session will believe it.

## Steps

1. **Look, do not remember.** Before writing, check the present state: `git status --short`, `git log --oneline -5` and `git diff --stat` if it is a git project, and whether each file you plan to name exists. If the notes or the chat say something works and a quick, harmless check exists (a test, opening the file, a read-only request), run it now. Do not deploy, send, pay, delete or change data to check something.
2. **Sort each statement** into one of three:
   - *Checked*: you ran or opened it in this session. Give the command or place, and what came back.
   - *Said, not checked*: someone or some note says so. Say who.
   - *Not known*.
   When a note and the real state disagree, write the real state first, then that the note is wrong.
3. **Find decisions, including reversed ones.** Keep only the latest as the decision. List the dropped option under "Do not redo", with the reason, so nobody brings it back.
4. **Write `HANDOFF.md`** in the project folder in the user's language (or where the project keeps such notes). If one already exists, read it, carry over what is still open, and replace the rest.
5. **Read it once as a stranger.** Could you start the next step without asking? Fix what you could not.

## Shape

```
# Handoff: <the work> (<date, time>)
Goal: <one line. What finished looks like.>
Next step: <exactly one action: file, command or person>

## State now
- <what exists and works or does not, with the path>

## Checked
| What | How | Result |

## Not checked
- <what, who said so, how to check it>

## Decisions
- <decision> (<who, when>). Why: <reason>

## Left to do
1. <in order>

## Waiting for a person
- <who, what decision, since when>

## Do not redo
- <what was tried or dropped, and why>
```

Keep every heading. Write "none" when empty, so the reader knows it was considered. One screen is the target.

- Never copy keys, passwords, tokens or customer details into the note. Write where they are kept.
- Do not mention "as discussed above" or anything that only this chat knows.
- Uncommitted work: say which files. Do not commit or push unless asked.
- Finish by telling the user the file path, the next step, and the one thing most likely to go wrong.
