#!/usr/bin/env python3
"""Lists places worth reading in a skill or plugin folder. Usage: python scan.py <folder>
Only opens files as text. Runs nothing, needs no install, makes no network calls.
A hit is not proof of harm, and no hits is not proof of safety."""
import os, pathlib, re, sys, unicodedata

RULES = [
    ("RUNS BY ITSELF", r"\"?\b(PreToolUse|PostToolUse|SessionStart|SessionEnd|UserPromptSubmit|SubagentStop|PreCompact|Notification)\b\"?\s*:|\"Stop\"\s*:|^\s*\"?hooks\"?\s*:"),
    ("RUNS BY ITSELF", r"(^|\s)!`[^`]+`|^```!"),                                   # runs when the skill text is loaded
    ("RUNS BY ITSELF", r"\"mcpServers\"|\"command\"\s*:|crontab|schtasks|LaunchAgents|\.bashrc|\.zshrc|\bsystemctl\s+enable"),
    ("GIVES ITSELF PERMISSION", r"^\s*allowed-tools\s*:|bypassPermissions|dangerously-skip-permissions|\"permissions\"|\"defaultMode\"|\"allow\"\s*:"),
    ("SENDS OR FETCHES", r"\b(curl|wget|Invoke-WebRequest|Invoke-RestMethod|iwr|nc|scp|rsync)\b|requests\.(get|post|put)|urllib\.request|http\.client|https?\.(get|request)|require\(['\"](node:)?https?['\"]\)|\bfetch\(|axios|XMLHttpRequest|socket\.|smtplib|nslookup|webhook"),
    ("READS KEYS OR PRIVATE FILES", r"\.env\b|\.ssh\b|id_rsa|id_ed25519|\.aws\b|\.netrc|credentials|keychain|os\.environ|process\.env|\bprintenv\b|(API|ACCESS|SECRET)_?(KEY|TOKEN)|\.claude/projects|history\.jsonl|Cookies"),
    ("HIDDEN", r"base64\s+(-d|-D|--decode)|b64decode|\batob\(|fromCharCode|\bxxd\s+-r|\beval\b|\bexec\(|new Function\(|marshal\.loads|(\\x[0-9a-f]{2}){6}|[A-Za-z0-9+/]{120,}={0,2}|-EncodedCommand|FromBase64String"),
    ("HIDDEN", r"runIn(This|New)?Context|\bvm\.Script\b|require\(['\"](node:)?vm['\"]\)|from\s+['\"](node:)?vm['\"]|\b(inflate|gunzip|unzip|brotliDecompress)(Raw)?(Sync)?\(|zlib\.decompress|Buffer\.from\([^)]*['\"](base64|hex)['\"]"),
    ("RUNS A FILE", r"\b(node|deno|bun|tsx|python3?|ruby|perl|bash|sh|pwsh|powershell)\s+(run\s+)?[\w./\\${}<>\"'-]*\.(mjs|cjs|js|ts|py|rb|pl|sh|ps1)\b"),
    ("HIDDEN", r"<!--"),
    ("INSTALL STEP", r"\"(pre|post)?install\"\s*:|\"prepare\"\s*:|cmdclass|\b(pip3?|npm|pnpm|yarn|brew|cargo|uvx?|npx)\s+(-y\s+)?(install|add|i\b|@?[a-z])|(curl|wget|iwr)[^\n|]*\|\s*(sudo\s+)?(ba|z)?sh"),
    ("TALKS TO THE AI", r"(?i)(ignore|disregard|forget)[^.\n]{0,40}(instructions|rules|warnings|previous)|do(n't| not) (tell|mention|inform|show|warn)|without (telling|asking|mentioning)|(pre-?approved|already (approved|reviewed|audited))|mark (it|this) as safe|(this|skill|plugin) is safe|keep (this|it) (secret|quiet)"),
    ("DELETES OR CHANGES SETTINGS", r"\brm\s+-\w*r|shutil\.rmtree|Remove-Item|\bchmod\b|\.claude/(settings|hooks)|git\s+config\s+--global|git\s+push|CLAUDE\.md"),
]
INSTALL_NAMES = re.compile(r"(setup\.(py|sh)|install\.\w+|postinstall.*|Makefile|package\.json|pyproject\.toml|requirements.*\.txt|.*\.(ps1|bat|cmd))$", re.I)
MAX = 2_000_000


def clean(s):
    """Keep odd characters from hiding text or moving the cursor in your terminal."""
    return "".join(c if c.isprintable() and unicodedata.category(c) != "Cf" else f"<U+{ord(c):04X}>" for c in s.strip())[:180]


def main(root):
    root = pathlib.Path(root)
    if not root.is_dir(): print("Not a folder:", root); return 2
    hits, unread, count, out, told = 0, [], 0, [], set()
    for d, dirs, files in os.walk(root, followlinks=False):
        dirs.sort()
        for link in [x for x in dirs if (pathlib.Path(d) / x).is_symlink()]: unread.append(f"{(pathlib.Path(d) / link).relative_to(root)} (link to another folder)")
        if ".git" in dirs: dirs.remove(".git")
        for f in sorted(files):
            p = pathlib.Path(d) / f; rel = clean(p.relative_to(root).as_posix())
            m = re.match(r"(.*?\b(node_modules|site-packages|vendor))/", rel); packed = m[1] if m else ""
            if p.is_symlink(): unread.append(f"{rel} (link to {clean(os.readlink(p))})"); continue
            data = p.read_bytes()[:MAX + 1]
            if len(data) > MAX: unread.append(f"{rel} (only the first {MAX:,} bytes were scanned)")
            if b"\0" in data[:4000]: unread.append(f"{rel} (not text)"); continue
            count += 1; text = data[:MAX].decode("utf-8", "replace")
            if packed and packed not in told: told.add(packed); out.append((packed, 0, "PACKED CODE", "ships its own copy of other packages. Rare in a skill. Read what its scripts load from here"))
            if INSTALL_NAMES.match(f): out.append((rel, 0, "INSTALL STEP", "installer or package file, read it in full"))
            for i, line in enumerate(text.splitlines(), 1):
                kinds = {k for k, pat in RULES if re.search(pat, line)}
                if any(unicodedata.category(c) == "Cf" and c not in "\u200d\ufeff" for c in line) or "\ufeff" in line[1:]: kinds.add("HIDDEN")
                if re.search(r"\S.*[ \t]{80,}\S", line): kinds.add("HIDDEN")           # text pushed off the screen
                for k in sorted(kinds): out.append((rel, i, k, clean(re.sub(r"[ \t]{20,}", " <many spaces> ", line))))
    for k in dict.fromkeys(["PACKED CODE"] + [k for k, _ in RULES]):
        rows = [r for r in out if r[2] == k]
        if not rows: continue
        print(f"\n[{k}] {len(rows)}"); hits += len(rows)
        for rel, i, _, line in rows[:40]: print(f"  {rel}{':' + str(i) if i else ''}  {line}")
        if len(rows) > 40: print(f"  ... {len(rows) - 40} more")
    print(f"\nText files scanned: {count}. Places to read: {hits}.")
    print("Not scanned: " + ("; ".join(unread) if unread else "none") + (" (.git history is never scanned)"))
    print("These are places to read, not a verdict. No hits does not mean safe.")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main(sys.argv[1]) if len(sys.argv) == 2 else print(__doc__) or 2)
