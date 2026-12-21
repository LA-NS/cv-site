"""Build index.html from cv.md (the CV text, unchanged) with pandoc and a 1990s plain-HTML shell. python3 build.py [variant]"""
import re, subprocess, sys
V = sys.argv[1] if len(sys.argv) > 1 else "H"   # H: typewriter, chosen with Jev on 21 Dec 2026
body = subprocess.run(["pandoc", "cv.md", "-f", "markdown", "-t", "html5", "--wrap=none"], capture_output=True, text=True, check=True).stdout
body = re.sub(r' id="[^"]*"', "", body)
body = body.replace("ORCID 0000-0001-7723-2641", 'ORCID <a href="https://orcid.org/0000-0001-7723-2641">0000-0001-7723-2641</a>', 1)
body = re.sub(r"\s*<colgroup>.*?</colgroup>", "", body, flags=re.S)
body = re.sub(r'<(th|td)( style="[^"]*")?>', r'<\1 valign="top" align="left">', body)
border = {"A": 1, "B": 1, "C": 0, "D": 0}.get(V, 0)
body = body.replace("<table>", f'<table border="{border}" cellpadding="4" cellspacing="0" width="100%">')
body = body.replace("<table ", '<div class="t"><table ').replace("</table>", "</table></div>")   # on phones only the table scrolls sideways
body = body.replace("<h2>", "<hr>\n<h2>")
body = re.sub(r"█+(?:[ \u00a0]█+)*", lambda m: '<span class="x">' + m.group(0) + "</span>", body)   # redactions: solid black bars of the original length
if V in ("B", "D", "E", "G", "J", "L"):
    body = re.sub(r"<h1>(.*?)</h1>\n<p>(.*?)</p>", r"<center>\n<h1>\1</h1>\n<p>\2</p>\n</center>", body, count=1)
css = {"A": "", "B": "", "C": "<style>body{max-width:44em;margin:2em auto;padding:0 1em}</style>\n",
       "D": "<style>body{max-width:50em;margin:1em auto;padding:0 1em}</style>\n",
       "E": "<style>body{max-width:46em;margin:1em auto;padding:0 1em}</style>\n",
       "F": "<style>body{max-width:46em;margin:2em auto;padding:0 1em}</style>\n",
       "G": "<style>body{max-width:46em;margin:1em auto;padding:0 1em} h2,h3{text-align:center}</style>\n",
       "H": "<style>body{max-width:52em;margin:1em auto;padding:0 1em;font-family:Courier,monospace;font-size:14px} table{font-size:inherit} p,li{overflow-wrap:break-word} div.t{overflow-x:auto} .x{background:#000;color:#000} @media (max-width:600px){table{font-size:12px}}</style>\n",
       "I": "",
       "J": "<style>h2,h3{text-align:center}</style>\n",
       "K": "<style>body{font-family:Courier,monospace;font-size:14px}</style>\n",
       "L": "<style>body{max-width:52em;margin:1em auto;padding:0 1em;font-family:Courier,monospace;font-size:14px}</style>\n"}[V]
bg = {"E": "#C0C0C0", "F": "#FFFFF0"}.get(V, "#FFFFFF")
html = f"""<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html>
<head>
<meta http-equiv="Content-Type" content="text/html; charset=utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Laurynas Adomaitis</title>
{css}</head>
<body bgcolor="{bg}" text="#000000" link="#0000EE" vlink="#551A8B" alink="#FF0000">
{body}</body>
</html>
"""
open(sys.argv[2] if len(sys.argv) > 2 else "index.html", "w", encoding="utf-8").write(html)
