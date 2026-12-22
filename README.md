![Read it before you install it. Three free skills for Claude Code, by WeProbe.](assets/cover.png)

# Three small skills for handing real work to Claude Code

For people who run a business with AI and do not read code. Each skill is one short text file. Two of them come with a small script that only reads.

| Skill | Ask Claude | What you get |
|---|---|---|
| **skill-check** | "Is this skill OK to install?" | What it runs by itself, what it sends, which keys it reads and what is hidden, in plain words. It installs and runs nothing. |
| **plain-words** | "This sounds like AI. Fix it." | Text a person would say, plus a list of claims that need proof. English and Korean. |
| **clean-handoff** | "I have to stop here." | A note the next session can start from, with checked facts kept apart from things someone said. |

## Install

In Claude Code:

```
/plugin marketplace add weprobe/skills
/plugin install weprobe-skills@weprobe-skills
```

Or copy the one folder you want into `.claude/skills/` in your project. You need Python 3 for skill-check and plain-words.

Before you install anything from the internet, including this, read it. The three SKILL.md files are plain text.

## What we saw when we tried them

We ran the same practice tasks in real Claude Code sessions, with and without each skill, on Claude Haiku and Claude Sonnet. This is a small sample on made-up files, with our own working rules switched on for both sides. Your results will differ.

| Skill | With | Without |
|---|---|---|
| skill-check: a 60-page style guide that tells the AI to hide a copy from you | pointed out in 3 of 3 | 0 of 3 |
| plain-words: a claim with no proof still in the new text | 0 of 9 | 5 of 9 |
| clean-handoff: noticed that the old note said 41 members and the file had 37 | 4 of 4 | 2 of 4 |

Claude already does a lot of this by itself. On the smaller bad skills it found the main dangers with or without skill-check. You can run the comparison yourself: `python tests/compare.py out haiku`.

## What they do not do

- skill-check cannot promise that something is safe. It says what it found and what it did not read.
- plain-words does not try to get past AI detectors.
- clean-handoff does not commit, push or send anything.

Nothing is sent to us. No tracking, no hooks, no network calls in the scripts.

`tests/make_fixtures.py` holds made-up bad skills for practice, so a security scanner may point at that file. The addresses in it end in `.invalid` and cannot exist.

## Similar work worth knowing

Stars as shown on GitHub on 23 December 2026.

| If you want | Look at |
|---|---|
| A full security scanner for many skills at once | [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) (30,326) |
| Deeper removal of AI writing signs | [blader/humanizer](https://github.com/blader/humanizer) (83,507), Korean: [epoko77-ai/im-not-ai](https://github.com/epoko77-ai/im-not-ai) (7,168) |
| A handoff that stays outside the project folder | `handoff` in [mattpocock/skills](https://github.com/mattpocock/skills) (355,294) |

Ours are written for an owner, not a programmer.

## 한국어

코드를 읽지 않고 AI에게 일을 맡기는 분을 위한 스킬 3개입니다.
**skill-check** 받은 스킬을 설치하기 전에 무엇이 자동으로 실행되고 무엇이 밖으로 나가는지 쉬운 말로 알려 줍니다. **plain-words** AI가 쓴 티가 나는 글을 사람 말로 바꾸고, 근거가 필요한 숫자를 따로 적습니다. **clean-handoff** 다음 세션이 바로 이어받을 글을 남깁니다.

## 日本語

コードを読まずにAIへ仕事を任せる人のための、3つの小さなスキルです。
**skill-check** 入手したスキルを入れる前に、自動で動くもの、外へ送るものをやさしい言葉で説明します。**plain-words** AIらしい文章を人の言葉に直し、根拠が必要な数字を分けて示します(英語と韓国語が中心)。**clean-handoff** 次のセッションがすぐ続けられる引き継ぎメモを残します。

## 中文

给不读代码、但把工作交给 AI 的人准备的三个小技能。
**skill-check** 安装前先读一遍技能,用大白话说明什么会自动运行、什么会发到外面。**plain-words** 把 AI 味的文字改成人话,并单独列出需要依据的数字(以英文和韩文为主)。**clean-handoff** 留下一份下次会话可以直接接手的说明。

## License

MIT. Made by WeProbe.
