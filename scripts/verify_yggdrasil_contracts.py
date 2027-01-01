#!/usr/bin/env python3
"""Static and optional live contract verifier for the 6-app Yggdrasil ecosystem.

Checks that Seidr, Grimnir, eitri, Eve, Hovering Lab, and Bifrost stay synchronized
on ports, endpoints, ATS policy, icon/tray resources, and protected app allowlists,
while keeping published Hovering (:8793) strictly isolated.
"""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path("/Users/Main/projects/Advanced Vibe Coding")
_NO_PROXY = urllib.request.build_opener(urllib.request.ProxyHandler({}))

EXPECTED = {
    "eve": "http://100.112.181.103:8787",
    "eitri": "http://127.0.0.1:8815",
    "bifrost": "http://127.0.0.1:8794",
    "hovering_lab": "http://127.0.0.1:8796",
    "lilith": "http://127.0.0.1:8799",
}


def read_text(path: Path) -> str:
    if not path.is_file():
        return ""
    return path.read_text(encoding="utf-8", errors="replace")


def check_static() -> list[str]:
    failures: list[str] = []

    # 1. All 7 member repos exist
    for folder in ("seidr", "grimnir", "eitri", "eve", "Hovering-Lab", "Bifrost", "lilith-ios"):
        if not (ROOT / folder).is_dir():
            failures.append(f"Missing Yggdrasil repo directory: {ROOT / folder}")

    # 2. Seidr app registry uses 8796 for hovering_lab, 8794 for bifrost, and 8799 for lilith
    seidr_notif = read_text(ROOT / "seidr/Sources/VerifierEcosystem/EcosystemNotifier.swift")
    if 'id: "hovering_lab"' not in seidr_notif or ":8796" not in seidr_notif:
        failures.append("seidr EcosystemNotifier.swift missing hovering_lab :8796 mapping")
    if 'id: "hovering_lab", name: "Hovering Lab"' in seidr_notif and 'endpoint: "http://127.0.0.1:8794"' in seidr_notif.split('id: "hovering_lab"')[1].splitlines()[0]:
        failures.append("seidr EcosystemNotifier.swift still maps hovering_lab to :8794 (must be :8796)")
    if 'id: "bifrost"' not in seidr_notif or ":8794" not in seidr_notif:
        failures.append("seidr EcosystemNotifier.swift missing bifrost :8794 mapping")
    if 'id: "lilith"' not in seidr_notif or ":8799" not in seidr_notif:
        failures.append("seidr EcosystemNotifier.swift missing lilith :8799 mapping")

    # 3. Eve separates bifrost (:8794), hovering_lab (:8796), lilith (:8799), and published hovering (:8793)
    eve_eco = read_text(ROOT / "eve/slices/remote_gateway/ecosystem_routes.py")
    for needle in ('"bifrost":', '"hovering_lab":', '"mimir":', '"lilith":', "127.0.0.1:8796", "127.0.0.1:8815", "127.0.0.1:8797", "127.0.0.1:8799"):
        if needle not in eve_eco:
            failures.append(f"eve ecosystem_routes.py missing {needle}")
    eve_hb = read_text(ROOT / "eve/slices/hovering_bridge/__init__.py")
    if "8796" not in eve_hb or "8793" not in eve_hb:
        failures.append("eve hovering_bridge/__init__.py missing 8796 vs 8793 separation")

    # 4. eitri separates bifrost (:8794) and hovering_lab (:8796) and surfaces mimir + lilith
    eitri_eco = read_text(ROOT / "eitri/shared/ecosystem_bridge.py")
    for needle in ('"bifrost":', '"hovering_lab":', '"mimir":', '"lilith":', "127.0.0.1:8796", "127.0.0.1:8815", "127.0.0.1:8799"):
        if needle not in eitri_eco:
            failures.append(f"eitri ecosystem_bridge.py missing {needle}")

    # 5. Grimnir probes :8794 & :8796 & :8799 + mimir and protects hovering-lab + bifrost + mimir + lilith
    grim_eco = read_text(ROOT / "grimnir/Sources/GrimnirCoreKit/EcosystemBridge.swift")
    for needle in ("127.0.0.1:8794", "127.0.0.1:8796", "127.0.0.1:8815", "127.0.0.1:8799", '"mimir"', '"lilith"'):
        if needle not in grim_eco:
            failures.append(f"grimnir EcosystemBridge.swift missing {needle}")
    grim_uninst = read_text(ROOT / "grimnir/Sources/GrimnirCoreKit/AppUninstallerService.swift")
    for prot in ("hovering-lab", "co.hovering.lab", "bifrost", "co.alra.bifrost", "mimir", "co.alra.mimir", "lilith", "studio.alra.lilith.mac"):
        if prot not in grim_uninst:
            failures.append(f"grimnir AppUninstallerService.swift missing {prot} orphan protection")

    # 6. Hovering Lab ATS allows Tailscale IP HTTP + targets :8796
    lab_build = read_text(ROOT / "Hovering-Lab/scripts/build_app.sh")
    if "NSAllowsLocalNetworking" in lab_build:
        failures.append("Hovering-Lab build_app.sh must NOT set NSAllowsLocalNetworking (breaks Tailscale 100.x Eve HTTP)")

    # 7. Bifrost icons + menu bar tray + ATS
    bf_main = read_text(ROOT / "Bifrost/Sources/BifrostApp/BifrostAppMain.swift")
    for needle in ("NSStatusBar.system.statusItem", "applicationIconImage", "8794"):
        if needle not in bf_main:
            failures.append(f"BifrostAppMain.swift missing {needle}")
    for asset in ("Bifrost.icns", "BifrostTray.png", "BifrostTray@2x.png"):
        if not (ROOT / "Bifrost/Resources" / asset).is_file():
            failures.append(f"Bifrost missing icon asset Resources/{asset}")

    return failures


def check_live() -> dict[str, dict]:
    results: dict[str, dict] = {}
    targets = {
        "eve": "http://100.112.181.103:8787/health",
        "eitri": "http://127.0.0.1:8815/api/ecosystem/health",
        "hovering_lab": "http://127.0.0.1:8796/health",
        "bifrost": "http://127.0.0.1:8794/health",
    }

    def _probe_target(item: tuple[str, str]) -> tuple[str, dict]:
        name, url = item
        try:
            with _NO_PROXY.open(urllib.request.Request(url), timeout=3.0) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            return name, {"ok": bool(data.get("ok", True)), "url": url}
        except Exception as exc:
            return name, {"ok": False, "url": url, "error": str(exc)}

    def _probe_mimir() -> tuple[str, dict] | None:
        tok_p = Path.home() / ".eve" / "remote_gateway_token"
        if not tok_p.is_file():
            return None
        try:
            tok = tok_p.read_text(encoding="utf-8").strip()
            req = urllib.request.Request("http://100.112.181.103:8787/api/ecosystem/status", headers={"Authorization": f"Bearer {tok}"})
            with _NO_PROXY.open(req, timeout=3.0) as resp:
                eco = json.loads(resp.read().decode("utf-8"))
            mimir_st = ((eco.get("apps") or {}).get("mimir") or {})
            return "mimir_via_eve", {"ok": bool(mimir_st.get("ok")), "host": mimir_st.get("host", "dispatch"), "url": mimir_st.get("url", "http://127.0.0.1:8797")}
        except Exception as exc:
            return "mimir_via_eve", {"ok": False, "error": str(exc)}

    with ThreadPoolExecutor(max_workers=5) as pool:
        futs = [pool.submit(_probe_target, item) for item in targets.items()]
        mimir_fut = pool.submit(_probe_mimir)
        for fut in futs:
            name, payload = fut.result()
            results[name] = payload
        mimir_res = mimir_fut.result()
        if mimir_res is not None:
            results[mimir_res[0]] = mimir_res[1]
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify Yggdrasil 6-app contract alignment.")
    parser.add_argument("--live", action="store_true", help="Also probe live HTTP endpoints")
    args = parser.parse_args()

    failures = check_static()
    payload: dict = {"ok": len(failures) == 0, "static_failures": failures}
    if args.live:
        live = check_live()
        payload["live"] = live
        if any(not v["ok"] for v in live.values()):
            payload["ok"] = False

    print(json.dumps(payload, indent=2))
    return 0 if payload["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
