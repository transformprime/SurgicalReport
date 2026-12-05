from pathlib import Path
from html.parser import HTMLParser
import re, subprocess, tempfile
p=Path(__file__).resolve().parents[1]/"SurgicalReport.html"
s=p.read_text(encoding="utf-8")
class Check(HTMLParser):
    def __init__(self): super().__init__(); self.ids=[]
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if "id" in a: self.ids.append(a["id"])
        assert not (tag in ("script","iframe") and a.get("src"))
        assert not (tag=="link" and a.get("href"))
c=Check(); c.feed(s); assert len(c.ids)==len(set(c.ids)); assert "connect-src 'none'" in s
scripts=re.findall(r"<script[^>]*>(.*?)</script>",s,re.S|re.I)
assert len(scripts)==2
with tempfile.TemporaryDirectory() as d:
    for i,script in enumerate(scripts):
        f=Path(d)/f"{i}.js"; f.write_text(script,encoding="utf-8"); subprocess.run(["node","--check",str(f)],check=True)
print("Static checks passed; browser behavior not tested.")
