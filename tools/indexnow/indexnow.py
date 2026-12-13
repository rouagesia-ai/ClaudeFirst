#!/usr/bin/env python3
"""IndexNow : prévient Bing (et les autres moteurs IndexNow) des pages modifiées.

Usage : python3 -I tools/indexnow/indexnow.py <commit_avant> <commit_après>
Lancé par .github/workflows/indexnow.yml après chaque push sur main.
Envoie seulement les pages HTML modifiées qui figurent dans le sitemap.
La clé est publique par conception : https://rouagesia.com/<clé>.txt
"""
import json
import os
import re
import subprocess
import sys
import urllib.request

KEY = "9415a66014cedff9dac22fd49569dd08"
HOST = "rouagesia.com"
BASE = "https://" + HOST
SITE = "rouages-ia-deploy-netlify 4"


def main(before, after):
    root = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()
    sitemap = open(os.path.join(root, SITE, "sitemap.xml"), encoding="utf-8").read()
    indexable = set(re.findall(r"<loc>(.*?)</loc>", sitemap))
    if not before or set(before) == {"0"}:
        files = subprocess.check_output(["git", "ls-files", SITE], text=True, cwd=root).splitlines()
    else:
        files = subprocess.check_output(["git", "diff", "--name-only", before, after, "--", SITE], text=True, cwd=root).splitlines()
    urls = []
    for f in files:
        if not f.endswith(".html"):
            continue
        rel = f[len(SITE) + 1:]
        u = "/" + rel
        u = re.sub(r"index\.html$", "", u)
        u = re.sub(r"\.html$", "", u)
        if BASE + u in indexable:
            urls.append(BASE + u)
    print(f"IndexNow : {len(urls)} page(s) modifiée(s)")
    for u in urls:
        print("  " + u)
    if not urls:
        return
    body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"{BASE}/{KEY}.txt", "urlList": urls[:10000]}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                                 headers={"Content-Type": "application/json; charset=utf-8"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print("Réponse IndexNow :", r.status)
    except urllib.error.HTTPError as e:
        print("Réponse IndexNow :", e.code, e.read()[:300])
        sys.exit(1)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "", sys.argv[2] if len(sys.argv) > 2 else "HEAD")
