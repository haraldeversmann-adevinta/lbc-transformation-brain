import json, os, sys, time, urllib.request
url = os.environ["SCRIPT_URL"]
secret = os.environ["WEBHOOK_SECRET"]
body = json.load(open(sys.argv[1], encoding="utf-8"))
body["secret"] = secret
body["ts"] = int(time.time() * 1000)
req = urllib.request.Request(url, data=json.dumps(body).encode("utf-8"),
                             headers={"Content-Type": "application/json"}, method="POST")
with urllib.request.urlopen(req, timeout=120) as r:
    print(r.read().decode("utf-8"))
