#!/usr/bin/env python3
"""Generate every image listed in originals/<look>/prompts.json.

Reads OPENAI_API_KEY from the environment or from .env at the repo root.
Keeps the PNG in originals/<look>/<name>.png and writes the web copy to
site/<look>/img/<name>.webp. Skips images whose PNG already exists.

    python3 tools/gen_images.py            # all looks
    python3 tools/gen_images.py 2-greens   # one look
    python3 tools/gen_images.py --model    # print the model that would be used
"""
import base64, json, os, pathlib, subprocess, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent
API = "https://api.openai.com/v1"


def key():
    k = os.environ.get("OPENAI_API_KEY")
    env = pathlib.Path(os.environ.get("GEN_ENV_FILE") or ROOT / ".env")
    if not k and env.exists():
        for line in env.read_text().splitlines():
            if line.strip().startswith("OPENAI_API_KEY="):
                k = line.split("=", 1)[1].strip().strip("\"'")
    if not k:
        sys.exit("No OPENAI_API_KEY in the environment or in .env")
    return k


def call(path, body=None):
    req = urllib.request.Request(
        API + path,
        data=json.dumps(body).encode() if body else None,
        headers={"Authorization": f"Bearer {key()}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=600) as r:
        return json.load(r)


def newest_model():
    # Newest full-size image model on the account: the latest gpt-image id, never a mini.
    ids = [m for m in call("/models")["data"] if m["id"].startswith("gpt-image") and "mini" not in m["id"]]
    if not ids:
        sys.exit("This key sees no gpt-image model")
    return max(ids, key=lambda m: m["created"])["id"]


def one(look, item, model):
    png = ROOT / "originals" / look / f"{item['name']}.png"
    # the shared set serves every look; a look's own set lives in its img folder
    webp = ROOT / "site" / (pathlib.Path("shared/photos/gen") if look == "shared" else pathlib.Path(look) / "img") / f"{item['name']}.webp"
    if not png.exists():
        body = {"model": model, "prompt": item["prompt"], "size": item.get("size", "1536x1024"),
                "quality": "high", "n": 1, "output_format": "png"}
        if item.get("transparent"):
            body["background"] = "transparent"
        try:
            data = call("/images/generations", body)["data"][0]["b64_json"]
        except Exception as e:  # report and go on; a rerun retries only the missing ones
            detail = e.read().decode()[:300] if hasattr(e, "read") else str(e)
            return f"FAIL {look}/{item['name']}: {detail}"
        png.write_bytes(base64.b64decode(data))
    webp.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["cwebp", "-quiet", "-q", "86", "-alpha_q", "100", str(png), "-o", str(webp)], check=True)
    return f"ok   {look}/{item['name']}"


def main():
    model = newest_model()
    print("model:", model)
    if "--model" in sys.argv:
        return
    only = os.environ.get("GEN_ONLY", "").split(",") if os.environ.get("GEN_ONLY") else None
    looks = [a for a in sys.argv[1:] if not a.startswith("-")] or sorted(
        p.parent.name for p in (ROOT / "originals").glob("*/prompts.json"))
    jobs = [(l, it) for l in looks for it in json.loads((ROOT / "originals" / l / "prompts.json").read_text())
            if not only or it["name"] in only]
    with ThreadPoolExecutor(4) as pool:
        for line in pool.map(lambda j: one(j[0], j[1], model), jobs):
            print(line, flush=True)


if __name__ == "__main__":
    main()
