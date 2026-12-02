import json
from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
from string import Template

MAX_IMAGES = 10
captures = []

PAGE = """<!doctype html>
<meta charset="utf-8">
<title>Captures</title>
<style>
  body { font-family: sans-serif; margin: 20px; }
  table { border-collapse: collapse; width: 100%; }
  th, td { border: 1px solid #ccc; padding: 8px; vertical-align: top; text-align: left; }
  img { max-width: 150px; max-height: 150px; margin: 2px; }
</style>
<h1>Captures ($count)</h1>
<table>
  <tr><th>Username</th><th>Password</th><th>10 last saved images in gallery</th></tr>
  $rows
</table>
"""

def render_page():
    rows = ""
    for c in reversed(captures):
        images = "".join(
            f'<img src="data:{escape(i["mime"])};base64,{escape(i["data"])}" alt="{escape(i["name"])}">'
            for i in c["images"]
        )
        rows += f"<tr><td>{escape(c['str1'])}</td><td>{escape(c['str2'])}</td><td>{images}</td></tr>\n"
    return Template(PAGE).substitute(count=len(captures), rows=rows)


class Handler(BaseHTTPRequestHandler):
    def reply(self, code, text, content_type="text/plain"):
        body = text.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", content_type + "; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/":
            self.reply(200, render_page(), "text/html")
        else:
            self.reply(404, "Not found")

    def do_POST(self):
        if self.path != "/capture":
            return self.reply(404, "Not found")

        try:
            length = int(self.headers["Content-Length"])
            data = json.loads(self.rfile.read(length))
            capture = {
                "str1": str(data["str1"]),
                "str2": str(data["str2"]),
                "images": [
                    {key: str(image[key]) for key in ("name", "mime", "data")}
                    for image in data.get("images", [])
                ],
            }
        except (KeyError, TypeError, ValueError):
            return self.reply(400, "Invalid JSON")

        if len(capture["images"]) > MAX_IMAGES:
            return self.reply(400, f"Too many images (max {MAX_IMAGES})")

        captures.append(capture)
        self.reply(200, "OK")


if __name__ == "__main__":
    print("Listening on http://127.0.0.1:8080")
    HTTPServer(("127.0.0.1", 8080), Handler).serve_forever()
    