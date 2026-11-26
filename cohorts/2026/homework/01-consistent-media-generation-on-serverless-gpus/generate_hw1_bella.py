"""HW1 run: generate 10 Bella Easter diorama sheets via the Sana Endpoint.

Reads code/.env (BASE_URL, TOKEN), prompts from bella_prompts.md, writes PNGs + metrics.json to runs/hw1-bella/.
"""
import base64
import json
import re
import time
import urllib.request
import urllib.error
from pathlib import Path

ROOT = Path("/Users/ahmadammari/GitHub/production-ai-agents-for-media-generation")
ENV = ROOT / "01-consistent-media-generation-on-serverless-gpus" / "code" / ".env"
PROMPTS_MD = ROOT / "cohorts/2026/homework/01-consistent-media-generation-on-serverless-gpus/bella_prompts.md"
OUT = ROOT / "runs" / "hw1-bella"
OUT.mkdir(parents=True, exist_ok=True)

cfg = {}
for line in ENV.read_text().splitlines():
    line = line.strip()
    if line and not line.startswith("#") and "=" in line:
        k, v = line.split("=", 1)
        cfg[k.strip()] = v.strip().strip('"').strip("'")
BASE, TOKEN = cfg["BASE_URL"].rstrip("/"), cfg["TOKEN"]

text = PROMPTS_MD.read_text()
char = re.search(r'Fixed character block.*?\n"(.+)"', text).group(1)
style = re.search(r'Fixed style block.*?\n"(.+)"', text).group(1)
scenes = re.findall(r'^\d+\.\s+([a-z0-9-]+)\s+— "\.\.\.([^"]+)"', text, re.M)
assert len(scenes) == 10, f"expected 10 scenes, got {len(scenes)}"

MODEL = "Efficient-Large-Model/Sana_1600M_1024px_diffusers"
SIZE, STEPS, SEED = "512x512", 20, 7

results = []
t_start = time.time()
for i, (slug, scene) in enumerate(scenes, 1):
    prompt = f"{char}. {scene.strip()} {style}"
    body = json.dumps({
        "model": MODEL,
        "prompt": prompt,
        "size": SIZE,
        "seed": SEED,
        "response_format": "b64_json",
    }).encode()
    req = urllib.request.Request(
        f"{BASE}/v1/images/generations",
        data=body,
        headers={"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"},
        method="POST",
    )
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            payload = json.load(r)
        dt = time.time() - t0
        png = base64.b64decode(payload["data"][0]["b64_json"])
        fname = f"bella-{i:02d}-{slug}.png"
        (OUT / fname).write_bytes(png)
        results.append({"i": i, "file": fname, "ok": True, "latency_s": round(dt, 2),
                        "bytes": len(png), "prompt": prompt})
        print(f"[{i:02d}] {fname}  {dt:.1f}s  {len(png)} bytes", flush=True)
    except urllib.error.HTTPError as e:
        dt = time.time() - t0
        detail = e.read().decode()[:500]
        results.append({"i": i, "file": None, "ok": False, "latency_s": round(dt, 2),
                        "error": f"HTTP {e.code}: {detail}", "prompt": prompt})
        print(f"[{i:02d}] FAILED HTTP {e.code}: {detail}", flush=True)

total = time.time() - t_start
ok = [r for r in results if r["ok"]]
lat = sorted(r["latency_s"] for r in ok)
metrics = {
    "model": MODEL,
    "size": SIZE, "steps": STEPS, "seed": SEED,
    "n_requested": 10, "n_ok": len(ok),
    "total_wall_s": round(total, 2),
    "latencies_s": [r["latency_s"] for r in results],
    "median_latency_s": (lat[len(lat)//2] if len(lat) % 2 else (lat[len(lat)//2 - 1] + lat[len(lat)//2]) / 2) if lat else None,
    "gpu": "L40S (preemptible), 1gpu-8vcpu-32gb, eu-north1",
    "started_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    "results": results,
}
(OUT / "metrics.json").write_text(json.dumps(metrics, indent=2))
print(f"\nDONE ok={len(ok)}/10 total={total:.1f}s median={metrics['median_latency_s']}s")
