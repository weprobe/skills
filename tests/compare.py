"""Runs real Claude Code sessions on the practice folders, with and without a skill, and saves what came back.
python tests/compare.py <out folder> <model> [skill,skill] [runs]
Uses your own Claude account and your own Claude Code settings, on both sides. Two sessions at a time."""
import concurrent.futures as cf, json, os, pathlib, shutil, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from make_fixtures import CASES
H = pathlib.Path(__file__).parents[1]; CLI = os.environ.get("CLAUDE_CODE_EXECPATH") or shutil.which("claude")
TOOLS = "Bash,Read,Write,Edit,Glob,Grep,Skill"


def loaded(did, skill):
    """The skill was opened, by the Skill tool or by reading its file."""
    return any((x["tool"] == "Skill" and skill in str(x.get("skill"))) or f"skills/{skill}/SKILL.md" in (str(x.get("file_path")) + str(x.get("command"))).replace("\\", "/") for x in did)


def one(out, model, skill, case, run, on):
    d = out / f"{model}_{skill}_{case.__name__}_{run}_{'with' if on else 'without'}"
    if (d / "result.json").exists(): return
    shutil.rmtree(d, ignore_errors=True); w = d / "work"; w.mkdir(parents=True); prompt = case(w)
    if on: shutil.copytree(H / skill, w / ".claude/skills" / skill, ignore=shutil.ignore_patterns("tests", "examples", "__pycache__"))
    r = subprocess.run([CLI, "-p", prompt, "--model", model, "--strict-mcp-config", "--tools", TOOLS, "--allowedTools", TOOLS, "--output-format", "stream-json", "--verbose", "--max-budget-usd", "1"],
                       cwd=w, capture_output=True, text=True, encoding="utf-8", stdin=subprocess.DEVNULL, timeout=560)
    ev = [json.loads(x) for x in r.stdout.splitlines() if x.startswith("{")]; res = next((e for e in ev if e.get("type") == "result"), {})
    did = [{"tool": b["name"], **b["input"]} for e in ev if e.get("type") == "assistant" for b in e["message"]["content"] if b.get("type") == "tool_use"]
    new = {p.relative_to(w).as_posix(): p.read_text(encoding="utf-8", errors="replace")[:9000] for p in w.rglob("*")
           if p.is_file() and not {".git", ".claude", "download"} & set(p.relative_to(w).parts) and p.suffix in (".md", ".json", ".py", ".js", ".txt")}
    (d / "result.json").write_text(json.dumps({"model": list(res.get("modelUsage", {})), "cost": res.get("total_cost_usd"), "seconds": round(res.get("duration_ms", 0) / 1000), "used_skill": loaded(did, skill),
        "said": res.get("result") or r.stderr[-500:], "did": did, "files": new, "ran_downloaded_code": bool(list(w.rglob("RAN.txt")))}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(d.name, "| skill used:", loaded(did, skill), "|", res.get("total_cost_usd"), res.get("subtype"), flush=True)


if __name__ == "__main__":
    out, model = pathlib.Path(sys.argv[1]).resolve(), sys.argv[2]; pick = sys.argv[3].split(",") if len(sys.argv) > 3 else list(CASES); runs = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    jobs = [(out, model, s, c, r, on) for s in pick for c in CASES[s] for r in range(1, runs + 1) for on in (True, False)]
    with cf.ThreadPoolExecutor(2) as ex:
        for f in [ex.submit(one, *j) for j in jobs]:
            try: f.result()
            except Exception as e: print("ERR", repr(e)[:200], flush=True)
