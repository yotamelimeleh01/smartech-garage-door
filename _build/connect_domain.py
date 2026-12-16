"""Connect smartechgaragedoor.com (Cloudflare DNS) to the GitHub Pages site.

Reads CLOUDFLARE_API_TOKEN from the User environment. Safe to re-run: existing records are left alone.
"""
import json
import os
import subprocess
import urllib.request

DOMAIN = "smartechgaragedoor.com"
REPO = "yotamelimeleh01/smartech-garage-door"
TOKEN = os.environ.get("CLOUDFLARE_API_TOKEN") or subprocess.run(
    ["powershell", "-NoProfile", "-Command", '[Environment]::GetEnvironmentVariable("CLOUDFLARE_API_TOKEN","User")'],
    capture_output=True, text=True).stdout.strip()
API = "https://api.cloudflare.com/client/v4"


def cf(method, path, body=None):
    req = urllib.request.Request(API + path, method=method, data=json.dumps(body).encode() if body else None,
                                 headers={"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        return json.load(e)


def main():
    assert TOKEN, "CLOUDFLARE_API_TOKEN is not set"
    zone = cf("GET", f"/zones?name={DOMAIN}")["result"][0]
    zid = zone["id"]
    print("zone", zid, zone["status"])
    existing = {(r["type"], r["name"], r["content"]) for r in cf("GET", f"/zones/{zid}/dns_records?per_page=200")["result"]}
    want = [("A", DOMAIN, f"185.199.{n}.153") for n in (108, 109, 110, 111)]
    want += [("AAAA", DOMAIN, f"2606:50c0:800{n}::153") for n in range(4)]
    want += [("CNAME", "www." + DOMAIN, "yotamelimeleh01.github.io")]
    for typ, name, content in want:
        if (typ, name, content) in existing:
            print("exists", typ, name, content)
            continue
        # DNS only (not proxied) so GitHub can issue the HTTPS certificate.
        r = cf("POST", f"/zones/{zid}/dns_records", {"type": typ, "name": name, "content": content, "ttl": 1, "proxied": False})
        print("add", typ, name, content, "ok" if r.get("success") else r.get("errors"))


if __name__ == "__main__":
    main()
