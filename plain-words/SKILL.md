---
name: plain-words
description: Rewrites text that sounds machine-written or overhyped so it reads like a person wrote it, in English or Korean, without adding facts. Also lists claims and numbers that have no source. Use whenever someone asks to rewrite or fix a page, post, email, button or app screen text because it "sounds like AI", is too salesy, or needs plain language ("humanize this", "make it plain", "remove the hype", "AI 티 나", "사람이 쓴 것처럼 고쳐 줘"), and before publishing copy.
---

# Plain words

Make the text sound like a person who knows the subject told a friend. Never pay for that with an invented fact.

## Steps

1. **Read who it is for.** One line: who reads this and what they should do next. If it is not clear, guess and say it is a guess.
2. **Run the finder.** `python "<this skill's folder>/scripts/find.py" "<file>"` (`python3` on most Macs), or read the text against the lists below if it is not in a file. It only points; some hits are fine where they are.
3. **Sort every claim and number.**
   - *Backed*: the text, a file or the user gives the source. Keep it exactly.
   - *Not backed*: "10x faster", "trusted by thousands", "studies show", "100% secure". Take it out of the rewrite and put it in the "Needs proof" list. Do not soften it into a new claim ("much faster" is still a claim) and do not swap in a different number. If the spot has to stay (a key in a file, a slot on a screen), leave it empty and say so. Do not fill it with a new line of your own.
4. **Rewrite.** Keep the meaning, the language, the length or shorter. Do not touch code, links, names, prices, dates, legal text, quotes from people, or placeholders like `{name}`.
5. **Compare.** Go through the original line by line. Every backed fact must still be there, and nothing may be new. Run the finder again on the result.

## What gives it away

| Sounds like a machine | Do this |
|---|---|
| Praise words with no fact behind them: seamless, robust, game-changing, effortless, powerful / 혁신적인, 완벽한, 압도적인, 차별화된 | Say what it does, or cut the word |
| Warm-up lines: "In today's fast-paced world", "Let's dive in" / "바쁜 현대 사회에서", "~에 대해 알아보겠습니다" | Start with the point |
| "It's not just X, it's Y" / "단순한 X가 아니라 Y입니다" | Say Y |
| Everything in threes, every bullet the same shape | Keep the ones that matter |
| Big verbs for small acts: leverage, unlock, elevate, empower / 극대화하다, 선사하다, 제공해 드립니다 | use, get, show / 늘리다, 주다 |
| The feature as the hero ("Our platform enables users to...") / "~할 수 있도록 도와드립니다" | The reader as the hero: "You can..." / "~할 수 있습니다" |
| Korean written as English: "~을 통해", "~에 있어서", "~되어집니다", "~의 경우" | "~으로", "~할 때", "~됩니다" |
| A closing line that repeats the opening | Cut it |
| Emoji, bold or long dashes on every line | Keep at most the one that helps |

Buttons say what happens: "Submit" → "Send my order". Errors say what to do next. Korean keeps one level of politeness from start to end.

Do not overdo it. Plain is not slang, jokes, or made-up personal stories. If a sentence is already plain, leave it.

## Give back

1. The rewritten text, ready to paste. If the user gave a file, edit the file only when they asked you to; otherwise show the text.
2. **Needs proof**: each claim you removed, and what would prove it. Write "none" if there are none.
3. **Changed**: up to five of the biggest changes, one line each.
