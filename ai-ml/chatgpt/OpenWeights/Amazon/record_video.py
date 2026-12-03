"""
Render an HTML animation that exposes window.explainer to an mp4, frame by frame.

The page must expose window.explainer = {DURATION, seek(t), pause()} where
seek(t) deterministically draws the frame at t seconds. Frames are captured by
seeking (not by screen-recording real time), so the video is smooth regardless
of machine load.

Usage:
  pip install playwright && playwright install chromium     # once
  python record_video.py transformer_explainer.html                 # -> .mp4
  python record_video.py transformer_explainer.html out.mp4 --fps 30
Requires ffmpeg on PATH.
"""

import argparse
import functools
import http.server
import os
import shutil
import subprocess
import tempfile
import threading

from playwright.sync_api import sync_playwright


def serve(directory: str) -> tuple[http.server.ThreadingHTTPServer, int]:
    """Serve the page over HTTP on a free localhost port (file:// can be blocked)."""
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=directory)
    handler.log_message = lambda *a: None
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, server.server_address[1]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("html")
    ap.add_argument("out", nargs="?")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--width", type=int, default=1280)
    ap.add_argument("--height", type=int, default=720)
    args = ap.parse_args()

    html = os.path.abspath(args.html)
    out = os.path.abspath(args.out or os.path.splitext(html)[0] + ".mp4")
    server, port = serve(os.path.dirname(html))
    frames = tempfile.mkdtemp(prefix="frames-")
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": args.width, "height": args.height})
            page.goto(f"http://127.0.0.1:{port}/{os.path.basename(html)}")
            page.wait_for_function("window.explainer && window.explainer.DURATION > 0")
            duration = page.evaluate("window.explainer.pause(); window.explainer.DURATION")
            n = int(duration * args.fps) + 1
            print(f"# {duration}s x {args.fps}fps = {n} frames")
            for i in range(n):
                t = min(i / args.fps, duration)
                # Seek, then wait two animation frames so the DOM is painted.
                page.evaluate("""t => new Promise(r => { window.explainer.seek(t);
                    requestAnimationFrame(() => requestAnimationFrame(r)); })""", t)
                page.screenshot(path=os.path.join(frames, f"f{i:05d}.png"))
                if i % (args.fps * 10) == 0:
                    print(f"  t={t:5.1f}s")
            browser.close()
        subprocess.run(
            ["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(args.fps),
             "-i", os.path.join(frames, "f%05d.png"), "-c:v", "libx264",
             "-pix_fmt", "yuv420p", "-crf", "20", "-movflags", "+faststart", out],
            check=True,
        )
        print(f"# wrote {out} ({os.path.getsize(out) / 1e6:.1f} MB)")
    finally:
        server.shutdown()
        shutil.rmtree(frames, ignore_errors=True)


if __name__ == "__main__":
    main()
