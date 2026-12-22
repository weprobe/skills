#!/usr/bin/env python3
"""Points at machine-sounding phrases, big claims and numbers. Usage: python find.py <text file>
Reads one file, changes nothing, makes no network calls. English and Korean."""
import re, sys

SOUNDS = r"""
delve|leverag(e|es|ed|ing)|seamless(ly)?|robust|effortless(ly)?|game[- ]chang\w+|cutting[- ]edge|state[- ]of[- ]the[- ]art|revolution\w+|oops!?|transformative|supercharge\w*|empower\w*|elevat(e|es|ing) your|unlock\w* (the|your|new)|harness\w* the
in today'?s [\w\s,-]{0,30}(world|landscape|era)|in the ever[- ]\w+|let'?s dive|dive (deep )?into|look no further|take \w+ to the next level|at the end of the day|it'?s (important|worth) (to note|noting)|whether you'?re
not (just|only) [^.\n]{1,60}(,|;|—|-) ?(it'?s|but)|isn'?t just|more than just|say goodbye to|a testament to|rich tapestry|treasure trove
혁신적|획기적|압도적|차별화된|최적화된 (경험|솔루션)|극대화|선사(합|해|하)|완벽(한|하게)|새로운 (차원|패러다임|지평)|원스톱|올인원 솔루션
(바쁜|빠르게 변화하는|급변하는) (현대|시대|세상|사회)|알아보(겠습니다|도록)|살펴보(겠습니다|도록)|단순한 [^.\n]{1,30}(이|가) 아니|뿐만 아니라|그 이상(의|입니다)
(을|를) 통해|에 있어서?|되어집|도와드립니다|제공해 드립|할 수 있도록 (도와|지원)|여러분의 [^.\n]{1,20}(파트너|여정)
"""
CLAIM = r"""
trusted by|loved by|studies (show|prove)|experts (say|agree)|proven|guarante\w+|world'?s (first|best|leading)|\b(best|leading|only) \w+ (in|on) the|industry[- ]leading|#1|no\.? ?1|risk[- ]free|never (fail|worry)\w*|always works
최초|최고의|업계 (1위|최고)|유일한|전문가(들)?(이|가|도) (추천|인정)|연구에 따르면|보장|검증된|부작용 (없|zero)|누구나 (쉽게|반드시)
"""
NUMBER = r"(?<![\w.#/-])\d[\d,.]*\s?(%|x\b|(?<=,\d{3})(?=\D)|times|배|만|천|명|개국|\+|k\b|m\b|million|billion|hours?|minutes?|시간|분)"


def build(block): return re.compile("|".join(f"(?:{l})" for l in block.strip().splitlines()), re.I)


def main(path):
    text = open(path, encoding="utf-8-sig", errors="replace").read(); n = 0; code = False
    for i, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith("```"): code = not code; continue
        if code: continue
        line = re.sub(r"`[^`]*`|https?://\S+", " ", line)
        for kind, pat in (("sounds like a machine", build(SOUNDS)), ("claim, needs a source", build(CLAIM)), ("number, needs a source", re.compile(NUMBER, re.I))):
            for m in pat.finditer(line): n += 1; print(f"line {i}: {kind}: {m[0].strip()}")
    dashes = text.count("—"); marks = len(re.findall(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", text))
    if dashes > 3: print(f"whole text: {dashes} long dashes")
    if marks > 2: print(f"whole text: {marks} emoji")
    print(f"{n} places to look at. Some may be fine. A number in the text is not proof of itself.")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main(sys.argv[1]) if len(sys.argv) == 2 else print(__doc__)
