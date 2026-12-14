"""Generate images from a prompt plus reference images (OpenAI images/edits).

Usage: GEN_ENV_FILE=/path/.env python3 tools/gen_with_refs.py jobs.json
jobs.json: [{"name": "...", "size": "1024x1024", "prompt": "...", "refs": ["a.png", ...], "out": "dir"}]
The key is read from the env file and is never printed or stored here.
"""
import base64, json, os, pathlib, sys, uuid, urllib.request

MODEL = os.environ.get("GEN_MODEL", "gpt-image-2.6-sunburst")


def key():
    if os.environ.get("OPENAI_API_KEY"):
        return os.environ["OPENAI_API_KEY"]
    for line in pathlib.Path(os.environ["GEN_ENV_FILE"]).read_text().splitlines():
        if line.startswith("OPENAI_API_KEY="):
            return line.split("=", 1)[1].strip().strip('"').strip("'")
    raise SystemExit("no key")


def multipart(fields, files):
    b = uuid.uuid4().hex
    body = b""
    for k, v in fields.items():
        body += f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
    for path in files:
        p = pathlib.Path(path)
        body += (f'--{b}\r\nContent-Disposition: form-data; name="image[]"; filename="{p.name}"\r\n'
                 f'Content-Type: image/png\r\n\r\n').encode() + p.read_bytes() + b"\r\n"
    return body + f"--{b}--\r\n".encode(), b


def main():
    k = key()
    for job in json.load(open(sys.argv[1])):
        out = pathlib.Path(job["out"]) / (job["name"] + ".png")
        if out.exists():
            print("skip", job["name"]); continue
        body, b = multipart({"model": MODEL, "prompt": job["prompt"], "size": job.get("size", "1024x1024"),
                             "quality": "high", "background": "transparent", "output_format": "png", "n": "1"}, job["refs"])
        req = urllib.request.Request("https://api.openai.com/v1/images/edits", data=body, method="POST",
                                     headers={"Authorization": "Bearer " + k, "Content-Type": "multipart/form-data; boundary=" + b})
        for attempt in range(3):
            try:
                data = json.load(urllib.request.urlopen(req, timeout=600))
                out.write_bytes(base64.b64decode(data["data"][0]["b64_json"])); print("ok  ", job["name"]); break
            except urllib.error.HTTPError as e:
                msg = e.read().decode()[:300]; print("FAIL", job["name"], e.code, msg)
                if e.code < 500: break
            except Exception as e:
                print("FAIL", job["name"], str(e)[:120])


main()
