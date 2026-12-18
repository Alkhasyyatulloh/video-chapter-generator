import argparse, re, sys
def parse_chapters(text):
    chapters = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"): continue
        m = re.match(r"^((?:\d+:)?\d{1,2}:\d{2}|\d+)\s+(.+)$", line)
        if not m: raise ValueError(f"bad chapter line: {line}")
        stamp, title = m.group(1), m.group(2).strip()
        seconds = sum(int(p) * 60 ** i for i, p in enumerate(reversed(stamp.split(":")))) if ":" in stamp else int(stamp)
        chapters.append((seconds, title))
    return chapters
def format_chapters(chapters):
    if not chapters: return ""
    warnings = []
    if chapters[0][0] != 0: warnings.append("first chapter should start at 0:00")
    for (s1, _), (s2, t2) in zip(chapters, chapters[1:]):
        if s2 <= s1: warnings.append(f"chapter '{t2}' is not after the previous one")
        elif s2 - s1 < 10: warnings.append(f"chapter before '{t2}' is shorter than 10s")
    lines = []
    for s, title in chapters:
        h, rem = divmod(s, 3600); m, sec = divmod(rem, 60)
        stamp = f"{h}:{m:02d}:{sec:02d}" if h else f"{m}:{sec:02d}"
        lines.append(f"{stamp} {title}")
    return "\n".join(lines), warnings
def main(argv=None):
    p = argparse.ArgumentParser(description="Generate YouTube chapters")
    p.add_argument("input", nargs="?"); a = p.parse_args(argv)
    text = open(a.input, encoding="utf-8").read() if a.input else sys.stdin.read()
    out, warnings = format_chapters(parse_chapters(text))
    print(out)
    for w in warnings: print(f"warning: {w}", file=sys.stderr)
    return 0
if __name__ == "__main__": raise SystemExit(main())
