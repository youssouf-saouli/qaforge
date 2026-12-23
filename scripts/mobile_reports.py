"""Make the generated pytest and coverage reports readable on phones.

pytest-html and coverage.py write pages without a viewport tag and with a fixed 800px width.
Run by build_reports.sh after the reports are generated. Safe to run twice.
"""
import pathlib

DOCS = pathlib.Path(__file__).resolve().parent.parent / "docs"
MARK = "<!-- phone layout -->"
CSS = """
body{min-width:0!important}
.controls,.filters,.collapse{flex-wrap:wrap}
#results-table{display:block;max-width:100%;overflow-x:auto}
#index,#source{max-width:100%;overflow-x:auto}
@media (max-width:760px){
 header .content,#index,footer .content{padding-left:1rem!important;padding-right:1rem!important}
 h1,h2,p{overflow-wrap:anywhere}
 #filter_container{float:none!important;margin:0 0 .5rem!important;position:static!important}
}
@media (pointer:coarse){
 button,.button,#filter{min-height:44px!important;font-size:16px!important}
 input[type=checkbox]{width:24px;height:24px}
 .filters label,.filters span{line-height:44px}
}
"""
TAG = f'{MARK}<meta name="viewport" content="width=device-width, initial-scale=1"><style>{CSS}</style>'

for page in [DOCS / "pytest-report.html", *sorted((DOCS / "coverage").glob("*.html"))]:
    html = page.read_text(encoding="utf-8")
    if MARK not in html:
        page.write_text(html.replace("</head>", TAG + "</head>", 1), encoding="utf-8")
