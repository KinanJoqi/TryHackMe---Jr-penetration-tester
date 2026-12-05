"""Build a printable, self-contained timeline from normalized evidence."""
from html import escape


def render(case):
    def tag(text):
        return escape(str(text), quote=True)

    sources = {}
    for item in case.timeline():
        sources[item["source"]] = sources.get(item["source"], 0) + 1
    options = '<option value="">Alle Quellen</option>' + "".join(
        f'<option value="{tag(source)}">{tag(source)} ({count})</option>' for source, count in sorted(sources.items()))
    rows = []
    for item in case.timeline():
        refs = " · ".join('<a href="#e-' + tag(key) + '">' + tag(key) + '</a>' for key in item["links"])
        rows.append(f'<article data-source="{tag(item["source"])}" id="e-{tag(item["id"])}">'
                    f'<div><time>{tag(item["utc"])}</time><small>{tag(item["source"])} · {tag(item["asset"])}</small></div>'
                    f'<div><b>{tag(item["id"])}</b> {tag(item["summary"])}<details><summary>Belegdetails</summary>'
                    f'<p>Rohzeit {tag(item["at"])}<br>Verweist auf {refs or "keinen früheren Beleg"}</p>'
                    '</details></div></article>')
    tasks = "".join(f'<li>{tag(q["prompt"])}<details><summary>Hinweis</summary>{tag(q["hint"])}</details></li>'
                    for q in case.questions)
    template = """<!doctype html><html lang="de"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>Fallbuch</title>
<style>*{box-sizing:border-box}body{margin:0;background:#f4efe4;color:#2c302a;font:16px/1.5 system-ui}
main{max-width:72rem;margin:auto;padding:3vw}header{border-top:5px solid #576d43}
h1{font:700 clamp(2rem,4vw,3.8rem)/1.07 Georgia,serif;max-width:24ch}
article{display:grid;grid-template-columns:minmax(14rem,1fr) 2fr;border-top:1px solid #b7b7a5;padding:.7rem 0;gap:1rem}
article:target{background:#ffefb8}small{display:block;color:#4a5749}details{margin:.35rem 0}
summary{cursor:pointer;color:#395534}select{font:inherit;padding:.45rem;background:white}a{color:#2d532e}
article[hidden]{display:none}@media(max-width:600px){article{grid-template-columns:1fr;gap:.2rem}}
@media print{select,label,script{display:none}article[hidden]{display:grid}article{break-inside:avoid}}</style>
<main><header><p>Security-Lernjournal · Fallbuch</p>"""
    return (template + "<h1>" + tag(case.title) + "</h1><p>" + tag(case.briefing) + "</p></header>"
            + "<h2>Untersuchungsfragen</h2><ol>" + tasks + "</ol><h2>Zeitstrahl</h2>"
            + '<label>Quellfilter <select id="sources">' + options + "</select></label>"
            + "<section>" + "".join(rows) + "</section></main>" + """
<script>
const sources = document.querySelector('#sources');
const entries = [...document.querySelectorAll('article')];
function filter() {
  for (const entry of entries) entry.hidden = Boolean(sources.value && entry.dataset.source !== sources.value);
}
sources.addEventListener('change', filter);
document.addEventListener('click', event => {
  if (event.target.closest('a[href^="#e-"]')) { sources.value = ''; filter(); }
});
</script></html>""")
