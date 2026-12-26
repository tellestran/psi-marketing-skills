#!/usr/bin/env python3
"""Xuất HTML thiết kế ra PNG hoặc PDF bằng Chrome/Chromium headless."""
import argparse, base64, fcntl, glob, json, os, select, shutil, subprocess, sys, tempfile, time
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent

def find_browser():
    if os.environ.get("CHROME_PATH"):
        return os.environ["CHROME_PATH"]
    for p in ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              "/Applications/Chromium.app/Contents/MacOS/Chromium",
              "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"]:
        if os.path.exists(p):
            return p
    hits = sorted(glob.glob(os.path.expanduser(
        "~/Library/Caches/ms-playwright/chromium-*/chrome-*/*.app/Contents/MacOS/*")))
    if hits:
        return hits[-1]
    for n in ["google-chrome", "chromium", "chromium-browser"]:
        if shutil.which(n):
            return shutil.which(n)
    sys.exit("Không tìm thấy Chrome/Chromium. Đặt biến CHROME_PATH hoặc dùng Browser pane để chụp.")

class Browser:
    """Điều khiển Chrome qua --remote-debugging-pipe (chỉ cần thư viện chuẩn, macOS/Linux).
    Cờ --screenshot của Chrome bị treo trên một số bản nên không dùng."""
    def __init__(self, profile):
        in_r, self.w = os.pipe(); self.r, out_w = os.pipe()
        # Chrome đọc lệnh ở fd 3 và trả lời ở fd 4
        hi_in, hi_out = fcntl.fcntl(in_r, fcntl.F_DUPFD, 10), fcntl.fcntl(out_w, fcntl.F_DUPFD, 10)
        def wire():
            os.dup2(hi_in, 3); os.dup2(hi_out, 4)
        self.p = subprocess.Popen(
            [find_browser(), "--headless=new", "--remote-debugging-pipe", "--hide-scrollbars",
             "--no-first-run", "--use-mock-keychain", "--allow-file-access-from-files",
             f"--user-data-dir={profile}"],
            preexec_fn=wire, close_fds=False, pass_fds=(),
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for fd in (in_r, out_w, hi_in, hi_out):
            os.close(fd)
        self.buf = b""; self.n = 0; self.events = []

    def read(self, deadline):
        while b"\0" not in self.buf:
            left = deadline - time.time()
            if left <= 0 or not select.select([self.r], [], [], left)[0]:
                raise TimeoutError("Chrome không phản hồi")
            chunk = os.read(self.r, 1 << 20)
            if not chunk:
                raise RuntimeError("Chrome đã thoát")
            self.buf += chunk
        msg, self.buf = self.buf.split(b"\0", 1)
        return json.loads(msg)

    def send(self, method, session=None, **params):
        self.n += 1
        msg = {"id": self.n, "method": method, "params": params}
        if session:
            msg["sessionId"] = session
        data = json.dumps(msg).encode() + b"\0"
        while data:
            data = data[os.write(self.w, data):]
        deadline = time.time() + 60
        while True:
            m = self.read(deadline)
            if m.get("id") == self.n:
                if "error" in m:
                    raise RuntimeError(f"{method}: {m['error']['message']}")
                return m["result"]
            self.events.append(m.get("method"))

    def wait(self, event):
        deadline = time.time() + 45
        while event not in self.events:
            self.events.append(self.read(deadline).get("method"))

    def close(self):
        self.p.kill(); self.p.wait()

# Chờ font và ảnh tải xong, trả về danh sách thứ bị thiếu
READY = """(async()=>{await Promise.all([...document.images].map(i=>i.decode().catch(()=>0)));
await document.fonts.ready;
const miss=[...document.images].filter(i=>!i.naturalWidth).map(i=>'ảnh '+i.getAttribute('src'));
const declared=new Set([...document.fonts].map(f=>f.family.replace(/"/g,'')));
for(const f of ['Playfair Display','Montserrat'].filter(f=>declared.has(f))){const got=await document.fonts.load('600 20px "'+f+'"','Ế').catch(()=>[]);
if(!got.length)miss.push('font '+f);}
return miss})()"""

def main():
    a = argparse.ArgumentParser()
    a.add_argument("html"); a.add_argument("-o", "--out", required=True)
    a.add_argument("--size", default="1080x1080", help="RỘNGxCAO, px")
    a.add_argument("--scale", type=float, default=1)
    a.add_argument("--transparent", action="store_true")
    a.add_argument("--pdf", action="store_true", help="khổ lấy từ @page trong CSS")
    o = a.parse_args()
    src = Path(o.html).resolve(); out = Path(o.out).resolve()
    w, h = (int(v) for v in o.size.lower().split("x"))
    # Bản tạm nằm cạnh file gốc để đường dẫn ảnh tương đối vẫn đúng
    fd, tmp = tempfile.mkstemp(suffix=".html", prefix=".render-", dir=src.parent)
    os.close(fd)
    Path(tmp).write_text(src.read_text("utf-8").replace("{{SKILL}}", SKILL.as_uri()), "utf-8")
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as prof:
        b = Browser(prof)
        try:
            tid = b.send("Target.createTarget", url="about:blank")["targetId"]
            s = b.send("Target.attachToTarget", targetId=tid, flatten=True)["sessionId"]
            b.send("Page.enable", s)
            b.send("Emulation.setDeviceMetricsOverride", s, width=w, height=h,
                   deviceScaleFactor=o.scale, mobile=False)
            if o.transparent:
                b.send("Emulation.setDefaultBackgroundColorOverride", s,
                       color={"r": 0, "g": 0, "b": 0, "a": 0})
            b.send("Page.navigate", s, url=Path(tmp).as_uri())
            b.wait("Page.loadEventFired")
            miss = b.send("Runtime.evaluate", s, expression=READY, awaitPromise=True,
                          returnByValue=True)["result"].get("value") or []
            if o.pdf:
                data = b.send("Page.printToPDF", s, preferCSSPageSize=True,
                              printBackground=True)["data"]
            else:
                data = b.send("Page.captureScreenshot", s, format="png")["data"]
            out.write_bytes(base64.b64decode(data))
        finally:
            b.close(); os.unlink(tmp)
    for m in miss:
        print("CẢNH BÁO thiếu " + m, file=sys.stderr)
    print(out)

if __name__ == "__main__":
    main()
