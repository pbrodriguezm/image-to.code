from bs4 import BeautifulSoup

def replace_with_mui(html):
    s = BeautifulSoup(html, "html.parser")
    for b in s.find_all("button"): b["class"] = b.get("class", []) + ["MuiButton", "MuiButton-contained"]
    for i in s.find_all("input"): i["class"] = i.get("class", []) + ["MuiTextField"]
    for p in s.find_all(["h1", "h2", "h3", "p", "span"]): p["class"] = p.get("class", []) + ["MuiTypography"]
    return str(s)
