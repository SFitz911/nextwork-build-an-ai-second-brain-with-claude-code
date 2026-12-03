"""Check the vault against its own rules: raw/ untouched, every page sourced, every link resolving, index and log complete, commands present."""
import hashlib, os, re, subprocess, sys
here = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(here)
for line in open("tests/raw.sha256"):
    h, p = line.split(); assert hashlib.sha256(open(p, "rb").read()).hexdigest() == h, f"{p} was modified"
pages = {f[:-3] for f in os.listdir("wiki") if f.endswith(".md") and f not in ("index.md", "log.md")}; assert len(pages) >= 8, pages
index, log = open("wiki/index.md").read(), open("wiki/log.md").read(); raws = set(os.listdir("raw"))
for p in sorted(pages):
    t = open(f"wiki/{p}.md").read(); assert re.match(r"^[a-z0-9-]+$", p), f"{p}: file name must be lower-kebab-case"
    assert "## Sources" in t and "## Related" in t, f"{p}: missing Sources or Related"
    cited = set(re.findall(r"raw/([\w.-]+\.md)", t.split("## Sources")[1])); assert cited and cited <= raws, f"{p}: sources {cited}"
    for l in re.findall(r"\[\[([^\]|#]+)", t): assert l.strip() in pages, f"{p}: broken link [[{l}]]"
    assert f"[[{p}]]" in index, f"{p}: not in index"
assert all(f in log for f in raws), "every raw note should appear in the log"
assert {"ingest", "query", "lint", "log"} <= {f[:-3] for f in os.listdir(".claude/commands")}
r = subprocess.run([sys.executable, "graph.py", "wiki", "/tmp/sb-graph.png"], capture_output=True, text=True); print(r.stdout.strip())
print("SECOND BRAIN OK")
