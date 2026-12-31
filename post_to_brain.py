import json, os, sys, time, urllib.request
url = os.environ["SCRIPT_URL"]
secret = os.environ["WEBHOOK_SECRET"]
body = json.load(open(sys.argv[1], encoding="utf-8"))
for item in body.get("items", []):
    fname = item.pop("transcriptFile", None)
    if fname:
        text = open(fname, encoding="utf-8").read()
        lines = [l for l in text.split("\n") if l.strip()]
        if "segmentCount" in item and len(lines) != item["segmentCount"]:
            sys.exit("Line count %d does not match segmentCount %s for %s" % (len(lines), item["segmentCount"], item.get("recordingId")))
        item["transcript"] = "\n".join(lines)
body["secret"] = secret
body["ts"] = int(time.time() * 1000)
req = urllib.request.Request(url, data=json.dumps(body).encode("utf-8"),
                             headers={"Content-Type": "application/json"}, method="POST")
with urllib.request.urlopen(req, timeout=180) as r:
    print(r.read().decode("utf-8"))
