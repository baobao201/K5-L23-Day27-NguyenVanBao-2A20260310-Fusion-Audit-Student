"""CVAT Audit Cockpit — Cong cu ho tro kiem dinh hop nhat Camera-LiDAR (Day 27 · Nhom N04).

Ghep 3 y tuong tu Xuong tinh nang CVAT:
  1. Den tin hieu camera (frame x cam) + Bac si xe do / xe chay + Quet do tre (f, f+1, f+2)
     khi co thu muc --data chua sequence_01..04 (tuyet doi khong cham sequence_05).
  2. Bo dinh tuyen luot mo anh toi uu (Audit Budget Router) tuan thu quy 30 luot / 10 seq / 3 track.
  3. Dong goi task CVAT chi chua frame nghi ngo (--build-flagged-zips) giam so frame phai luot.

Chay tu goc repo:
  python ket-qua/tinh-nang/cvat_audit_cockpit.py --data data --ket-qua ket-qua --out ket-qua/tinh-nang/cockpit_report.html
Neu may chua giai nen data/, script van chay sach tren ket-qua/ de xuat ke hoach luot mo anh va bang tong hop.
"""

import argparse
import csv
import html
import json
import math
import sys
import zipfile
from pathlib import Path

import numpy as np
import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from build_cvat_task import load_sequence, pcd_bytes, sidecar  # noqa: E402
from day27_geometry import project_box, velo_to_cam  # noqa: E402
from fusion_checks_l2 import DEFAULTS, load_context  # noqa: E402

PRACTICE_SEQS = ("sequence_01", "sequence_02", "sequence_03", "sequence_04")
MAX_BUDGET = 30
MAX_PER_SEQ = 10
MAX_PER_TRACK = 3


def load_thresholds(ket_qua_dir: Path) -> dict:
    """Doc thresholds.yaml cua nhom, bo sung gia tri mac dinh."""
    th_path = ket_qua_dir / "thresholds.yaml"
    if not th_path.is_file():
        return dict(DEFAULTS)
    loaded = yaml.safe_load(th_path.read_text(encoding="utf-8")) or {}
    return {**DEFAULTS, **loaded}


def load_flags(ket_qua_dir: Path) -> list[dict]:
    """Doc flags_01..04.csv (chi 4 sequence thuc hanh, khong doc flags_holdout)."""
    rows = []
    for i in range(1, 5):
        path = ket_qua_dir / f"flags_0{i}.csv"
        if not path.is_file():
            continue
        with path.open(newline="", encoding="utf-8-sig") as handle:
            rows.extend(csv.DictReader(handle))
    return rows


def load_health(ket_qua_dir: Path) -> dict[str, list[dict]]:
    """Doc track_health_01..04.csv theo ten sequence."""
    out = {}
    for i in range(1, 5):
        seq = f"sequence_0{i}"
        path = ket_qua_dir / f"track_health_0{i}.csv"
        if not path.is_file():
            continue
        with path.open(newline="", encoding="utf-8-sig") as handle:
            tracks = []
            for r in csv.DictReader(handle):
                tracks.append(
                    {
                        "seq": r["seq"],
                        "track_id": int(r["track_id"]),
                        "frames": int(r["frames"]),
                        "speed_ms": float(r["speed_ms"]),
                        "l_mean": float(r["l_mean"]),
                        "size_cv": float(r["size_cv"]),
                        "max_yaw_jump_deg": float(r["max_yaw_jump_deg"]),
                        "median_residual_px": float(r["median_residual_px"]) if r["median_residual_px"] else None,
                    }
                )
            out[seq] = tracks
    return out


def load_audit_log(ket_qua_dir: Path) -> list[dict]:
    """Doc nhat ky mo anh hien co cua nhom."""
    path = ket_qua_dir / "audit_log.csv"
    if not path.is_file():
        return []
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def _pick_pair_tracks(health_rows: list[dict], moving_speed: float) -> tuple[int, int]:
    """Chon 1 xe do va 1 xe chay dai dien (du 20 frame, residual sach nhat)."""
    complete = [r for r in health_rows if r["frames"] >= 15 and r["median_residual_px"] is not None]
    pool = complete or health_rows
    static = [r for r in pool if r["speed_ms"] <= moving_speed]
    moving = [r for r in pool if r["speed_ms"] > moving_speed]
    static_pick = min(static, key=lambda r: (r["median_residual_px"] or 99.0, r["track_id"])) if static else pool[0]
    moving_pick = min(moving, key=lambda r: (r["median_residual_px"] or 99.0, r["track_id"])) if moving else pool[-1]
    return static_pick["track_id"], moving_pick["track_id"]


def build_router_plan(
    flags: list[dict],
    health_by_seq: dict[str, list[dict]],
    thresholds: dict,
    audit_rows: list[dict],
) -> dict:
    """Lap ke hoach mo anh toi uu de xac nhan du co voi it luot nhat."""
    moving_speed = float(thresholds["moving_speed_ms"])
    candidates = []
    alt_cams = ["cam01", "cam05", "cam03"]

    for idx, f in enumerate(flags, 1):
        seq = f["seq"]
        rule = f["rule"]
        cam = f["cam"] or "cam01"
        f_from = int(f["frame_from"])
        f_to = int(f["frame_to"])
        tid = f["track_id"].strip()
        tracks = health_by_seq.get(seq, [])

        if rule in ("calib_step", "moving_only"):
            st_id, mv_id = _pick_pair_tracks(tracks, moving_speed) if tracks else (1, 7)
            candidates.append(
                {
                    "flag_idx": idx,
                    "seq": seq,
                    "rule": rule,
                    "frame": f_from,
                    "track_id": st_id,
                    "cam": cam,
                    "priority": 1,
                    "why": f"Xe do doi chung {rule} tai frame bat dau {f_from}",
                }
            )
            candidates.append(
                {
                    "flag_idx": idx,
                    "seq": seq,
                    "rule": rule,
                    "frame": f_from,
                    "track_id": mv_id,
                    "cam": cam,
                    "priority": 1,
                    "why": f"Xe chay doi chung {rule} tai frame {f_from} de tach calib vs dong bo",
                }
            )
        elif rule in ("size_drift", "size_plausible"):
            candidates.append(
                {
                    "flag_idx": idx,
                    "seq": seq,
                    "rule": rule,
                    "frame": f_from,
                    "track_id": int(tid),
                    "cam": "cam01",
                    "priority": 1,
                    "why": f"Kiem tra dau doan {rule} (frame {f_from})",
                }
            )
            if f_to != f_from:
                candidates.append(
                    {
                        "flag_idx": idx,
                        "seq": seq,
                        "rule": rule,
                        "frame": f_to,
                        "track_id": int(tid),
                        "cam": "cam01",
                        "priority": 2,
                        "why": f"Xac nhan {rule} keo dai den cuoi doan (frame {f_to})",
                    }
                )
        elif rule == "yaw_flip":
            candidates.append(
                {
                    "flag_idx": idx,
                    "seq": seq,
                    "rule": rule,
                    "frame": f_from,
                    "track_id": int(tid),
                    "cam": "cam01",
                    "priority": 1,
                    "why": f"Kiem tra huong dau xe ngay tai frame lat yaw ({f_from})",
                }
            )
        elif rule == "implied_speed":
            candidates.append(
                {
                    "flag_idx": idx,
                    "seq": seq,
                    "rule": rule,
                    "frame": f_to,
                    "track_id": int(tid),
                    "cam": "cam01",
                    "priority": 1,
                    "why": f"Phan biet ID swap vs dat nham tam ngay sau buoc nhay (frame {f_to})",
                }
            )
        elif rule == "no_support":
            mid = (f_from + f_to) // 2
            candidates.append(
                {
                    "flag_idx": idx,
                    "seq": seq,
                    "rule": rule,
                    "frame": f_from,
                    "track_id": int(tid),
                    "cam": "cam01",
                    "priority": 1,
                    "why": f"Kiem tra thieu diem LiDAR khi track moi xuat hien (frame {f_from})",
                }
            )
            if mid != f_from and mid != f_to:
                candidates.append(
                    {
                        "flag_idx": idx,
                        "seq": seq,
                        "rule": rule,
                        "frame": mid,
                        "track_id": int(tid),
                        "cam": alt_cams[1],
                        "priority": 2,
                        "why": f"Doi goc cam05 giua doan (frame {mid}) de loai tru che khuat",
                    }
                )
            if f_to != f_from:
                candidates.append(
                    {
                        "flag_idx": idx,
                        "seq": seq,
                        "rule": rule,
                        "frame": f_to,
                        "track_id": int(tid),
                        "cam": "cam01",
                        "priority": 2,
                        "why": f"Kiem tra frame cuoi truoc khi track bien mat ({f_to})",
                    }
                )

    # Loc theo dung 3 gioi han cung: <= 30 tong, <= 10/seq, <= 3/track
    selected = []
    seen_keys = set()
    per_seq = {}
    per_track = {}
    for c in sorted(candidates, key=lambda x: (x["priority"], x["seq"], x["frame"], x["track_id"])):
        key = (c["seq"], c["frame"], c["track_id"], c["cam"])
        if key in seen_keys:
            continue
        if len(selected) >= MAX_BUDGET:
            break
        if per_seq.get(c["seq"], 0) >= MAX_PER_SEQ:
            continue
        if per_track.get((c["seq"], c["track_id"]), 0) >= MAX_PER_TRACK:
            continue
        seen_keys.add(key)
        per_seq[c["seq"]] = per_seq.get(c["seq"], 0) + 1
        per_track[(c["seq"], c["track_id"])] = per_track.get((c["seq"], c["track_id"]), 0) + 1
        selected.append(c)

    # Thong ke truoc / sau theo tung sequence
    seq_stats = {}
    for seq in PRACTICE_SEQS:
        seq_flags = [f for f in flags if f["seq"] == seq]
        flagged_frames = set()
        for f in seq_flags:
            flagged_frames.update(range(int(f["frame_from"]), int(f["frame_to"]) + 1))
        plan_rows = [r for r in selected if r["seq"] == seq]
        plan_frames = sorted({r["frame"] for r in plan_rows})
        logged_rows = [r for r in audit_rows if r["seq"] == seq]
        seq_stats[seq] = {
            "total_frames": 20,
            "flags_count": len(seq_flags),
            "flagged_span_frames": len(flagged_frames),
            "router_frames": len(plan_frames),
            "router_frame_list": plan_frames,
            "router_views": len(plan_rows),
            "logged_views": len(logged_rows),
        }

    total_logged = len(audit_rows)
    return {
        "plan": selected,
        "seq_stats": seq_stats,
        "total_router_views": len(selected),
        "total_router_frames": sum(v["router_frames"] for v in seq_stats.values()),
        "total_logged_views": total_logged,
        "remaining_budget": max(0, MAX_BUDGET - total_logged),
        "remaining_after_router": max(0, MAX_BUDGET - len(selected)),
    }


def _lag_scan(ctx: dict, cam: str, frame_from: int, frame_to: int) -> dict:
    """Quet do tre f, f+1, f+2 tren xe chay cua mot camera."""
    size = ctx["calib"]["image_size"]
    intrinsic = ctx["calib"]["intrinsic"][cam]
    mounts = ctx["calib"]["cam_to_velo_by_frame"][cam]
    by_frame = {f["frame"]: f for f in ctx["labels"]}
    deltas = (0, 1, 2)
    dists = {d: [] for d in deltas}
    best_at = {d: 0 for d in deltas}
    pairs = 0

    for f_idx in range(frame_from, frame_to + 1):
        if any(f_idx + d not in by_frame for d in deltas):
            continue
        dets = np.array(ctx["dets"][f_idx].get(cam) or np.zeros((0, 4)))
        if not len(dets):
            continue
        centres = (dets[:, :2] + dets[:, 2:]) / 2
        extrinsic = velo_to_cam(mounts[f_idx])
        objs_by_delta = {
            d: {o["track_id"]: o for o in by_frame[f_idx + d]["objects"]}
            for d in deltas
        }
        common_tids = set(objs_by_delta[0]) & set(objs_by_delta[1]) & set(objs_by_delta[2])
        for tid in sorted(common_tids):
            if ctx["speeds"].get(tid, 0.0) <= ctx["th"]["moving_speed_ms"]:
                continue
            per_d = {}
            valid = True
            for d in deltas:
                box = project_box(objs_by_delta[d][tid], intrinsic, extrinsic, size)
                if box is None:
                    valid = False
                    break
                c = np.array([(box[0] + box[2]) / 2, (box[1] + box[3]) / 2])
                if not (0 <= c[0] <= size[0] and 0 <= c[1] <= size[1]):
                    valid = False
                    break
                per_d[d] = float(np.linalg.norm(centres - c, axis=1).min())
            if not valid:
                continue
            pairs += 1
            for d in deltas:
                dists[d].append(per_d[d])
            best_d = min(deltas, key=lambda d: per_d[d])
            best_at[best_d] += 1

    return {
        "pairs": pairs,
        "medians": {d: round(float(np.median(dists[d])), 2) if dists[d] else None for d in deltas},
        "best_counts": best_at,
    }


def analyze_raw_sequences(data_dir: Path, thresholds: dict) -> dict | None:
    """Neu co data/sequence_01..04, tinh den tin hieu camera & chan doan xe do/xe chay."""
    available = [s for s in PRACTICE_SEQS if (data_dir / s / "labels.json").is_file()]
    if not available:
        return None

    out = {"sequences": {}, "lag_scans": []}
    for seq in available:
        ctx = load_context(data_dir / seq, thresholds)
        cams = sorted(ctx["calib"]["intrinsic"].keys())
        frame_ids = sorted(f["frame"] for f in ctx["labels"])
        matrix = {c: {} for c in cams}
        cam_summary = {}

        for cam in cams:
            focal = float(ctx["calib"]["intrinsic"][cam][0][0])
            all_static, all_moving, red_frames, yellow_frames = [], [], [], []
            for f in frame_ids:
                rows = [r for r in ctx["residuals"] if r["cam"] == cam and r["frame"] == f]
                vals = [r["px"] for r in rows]
                st = [r["px"] for r in rows if not r["moving"]]
                mv = [r["px"] for r in rows if r["moving"]]
                med = float(np.median(vals)) if vals else 0.0
                deg = math.degrees(math.atan(med / focal)) if vals else 0.0
                st_med = float(np.median(st)) if st else None
                mv_med = float(np.median(mv)) if mv else None
                gap = (mv_med - st_med) if (mv_med is not None and st_med is not None) else 0.0

                if deg > 0.8 or gap > thresholds["moving_px"]:
                    status = "RED"
                    red_frames.append(f)
                elif deg > thresholds["calib_deg"] or gap > thresholds["moving_px"] * 0.6:
                    status = "YELLOW"
                    yellow_frames.append(f)
                else:
                    status = "GREEN"

                matrix[cam][f] = {
                    "med": round(med, 2),
                    "deg": round(deg, 2),
                    "static": round(st_med, 2) if st_med is not None else None,
                    "moving": round(mv_med, 2) if mv_med is not None else None,
                    "gap": round(gap, 2),
                    "status": status,
                }
                if st_med is not None:
                    all_static.append(st_med)
                if mv_med is not None:
                    all_moving.append(mv_med)

            # Chan doan goc tren cam
            st_overall = float(np.median(all_static)) if all_static else 0.0
            mv_overall = float(np.median(all_moving)) if all_moving else 0.0
            st_red = [matrix[cam][f]["static"] for f in red_frames if matrix[cam][f]["static"] is not None]
            mv_red = [matrix[cam][f]["moving"] for f in red_frames if matrix[cam][f]["moving"] is not None]
            if red_frames:
                st_seg = float(np.median(st_red)) if st_red else st_overall
                mv_seg = float(np.median(mv_red)) if mv_red else mv_overall
                if st_seg > 8.73:
                    diag = "CALIBRATION (SNS)"
                elif mv_seg - st_seg > thresholds["moving_px"]:
                    diag = "TIME-SYNC (SNS/PRC)"
                    lag = _lag_scan(ctx, cam, min(red_frames), max(red_frames))
                    out["lag_scans"].append({"seq": seq, "cam": cam, "from": min(red_frames), "to": max(red_frames), **lag})
                else:
                    diag = "REVIEW"
            else:
                st_seg, mv_seg = st_overall, mv_overall
                diag = "CLEAN"

            cam_summary[cam] = {
                "static_med_px": round(st_seg, 2),
                "moving_med_px": round(mv_seg, 2),
                "red_frames": red_frames,
                "yellow_frames": yellow_frames,
                "diagnosis": diag,
            }

        out["sequences"][seq] = {"frames": frame_ids, "cams": cams, "matrix": matrix, "cam_summary": cam_summary}
    return out


def build_flagged_zips(data_dir: Path, flags: list[dict], out_dir: Path) -> list[dict]:
    """Dong goi zip CVAT 3D chi gom cac frame bi co (ngoai repo)."""
    resolved_out = out_dir.resolve()
    if resolved_out == REPO_ROOT or REPO_ROOT in resolved_out.parents:
        raise SystemExit(f"Tu choi ghi zip vao trong repo: {resolved_out}. Hay chi dinh thu muc ngoai repo (vd. ../d27-cvat-flagged).")

    resolved_out.mkdir(parents=True, exist_ok=True)
    built = []
    for seq in PRACTICE_SEQS:
        seq_dir = data_dir / seq
        if not (seq_dir / "calib_log.json").is_file():
            continue
        flagged_frames = sorted({
            f
            for fl in flags
            if fl["seq"] == seq
            for f in range(int(fl["frame_from"]), int(fl["frame_to"]) + 1)
        })
        if not flagged_frames:
            built.append({"seq": seq, "zip": None, "kept": 0, "total": 20})
            continue

        frames, calib = load_sequence(seq_dir, cams=None)
        keep_set = set(flagged_frames)
        out_zip = resolved_out / f"{seq}_flagged.zip"
        tmp = out_zip.with_suffix(".tmp.pcd")
        kept = 0
        with zipfile.ZipFile(out_zip, "w", zipfile.ZIP_DEFLATED) as archive:
            for idx, (stem, lidar) in enumerate(frames):
                if idx not in keep_set:
                    continue
                kept += 1
                archive.writestr(f"{stem}/{stem}.pcd", pcd_bytes(lidar, tmp))
                for cam, info in calib.items():
                    image = seq_dir / f"cameras/{cam}/{stem}.jpg"
                    if not image.exists():
                        continue
                    mount = np.asarray(info["mount"](idx), float)
                    archive.write(image, f"{stem}/{cam}.jpg")
                    archive.writestr(f"{stem}/{cam}.jpg.json", json.dumps(sidecar(info["K"], mount)))
        tmp.unlink(missing_ok=True)
        built.append({"seq": seq, "zip": str(out_zip), "kept": kept, "total": len(frames)})
    return built


def render_html_report(
    out_path: Path,
    thresholds: dict,
    flags: list[dict],
    router: dict,
    raw_analysis: dict | None,
    zips_built: list[dict] | None,
) -> None:
    """Sinh bao cao HTML tu chua (khong CDN, khong anh chup du lieu)."""
    out_path.parent.mkdir(parents=True, exist_ok=True)

    seq_rows_html = []
    for seq in PRACTICE_SEQS:
        st = router["seq_stats"][seq]
        frames_str = ", ".join(str(x) for x in st["router_frame_list"]) or "—"
        seq_rows_html.append(
            f"<tr><td><code>{seq}</code></td>"
            f"<td>{st['flags_count']}</td>"
            f"<td>{st['flagged_span_frames']}/20</td>"
            f"<td><strong>{st['router_frames']}/20</strong> ({html.escape(frames_str)})</td>"
            f"<td><strong>{st['router_views']}</strong></td>"
            f"<td>{st['logged_views']}</td></tr>"
        )

    plan_rows_html = []
    for i, p in enumerate(router["plan"], 1):
        plan_rows_html.append(
            f"<tr><td>{i}</td><td><code>{p['seq']}</code></td><td>{p['frame']}</td>"
            f"<td><code>{p['track_id']}</code></td><td><code>{p['cam']}</code></td>"
            f"<td><span class='badge'>{html.escape(p['rule'])}</span></td>"
            f"<td>{html.escape(p['why'])}</td></tr>"
        )

    raw_section = ""
    if raw_analysis:
        blocks = []
        for seq, info in raw_analysis["sequences"].items():
            hdr = "".join(f"<th>F{f}</th>" for f in info["frames"])
            cam_rows = []
            for cam in info["cams"]:
                cells = []
                for f in info["frames"]:
                    cell = info["matrix"][cam][f]
                    cls = cell["status"].lower()
                    tip = f"{cam} F{f}: med={cell['med']}px ({cell['deg']} deg), do={cell['static']}, chay={cell['moving']}"
                    cells.append(f"<td class='tl-{cls}' title='{html.escape(tip)}'>{cell['med']:.0f}</td>")
                cs = info["cam_summary"][cam]
                cam_rows.append(
                    f"<tr><td><strong>{cam}</strong></td>{''.join(cells)}"
                    f"<td>{cs['static_med_px']} / {cs['moving_med_px']} px</td>"
                    f"<td><span class='diag'>{html.escape(cs['diagnosis'])}</span></td></tr>"
                )
            blocks.append(
                f"<h3>{seq} · Luoi den tin hieu (so trong o = do lech trung vi px)</h3>"
                f"<div class='scroll'><table><thead><tr><th>Cam</th>{hdr}<th>Do / Chay</th><th>Chan doan</th></tr></thead>"
                f"<tbody>{''.join(cam_rows)}</tbody></table></div>"
            )
        lag_html = ""
        if raw_analysis["lag_scans"]:
            lag_rows = []
            for lg in raw_analysis["lag_scans"]:
                m = lg["medians"]
                lag_rows.append(
                    f"<tr><td>{lg['seq']}</td><td>{lg['cam']}</td><td>{lg['from']}–{lg['to']}</td>"
                    f"<td>{lg['pairs']}</td><td>{m[0]} px</td><td>{m[1]} px</td><td>{m[2]} px</td>"
                    f"<td>f+2 tot nhat: {lg['best_counts'][2]}/{lg['pairs']}</td></tr>"
                )
            lag_html = (
                "<h3>Quet do tre thoi gian (f, f+1, f+2)</h3>"
                "<table><thead><tr><th>Seq</th><th>Cam</th><th>Frame</th><th>So cap</th>"
                "<th>f</th><th>f+1</th><th>f+2</th><th>Ket luan</th></tr></thead>"
                f"<tbody>{''.join(lag_rows)}</tbody></table>"
            )
        raw_section = f"<section class='card'><h2>2. Den tin hieu Camera &amp; Bac si Xe do / Xe chay (tu --data)</h2>{''.join(blocks)}{lag_html}</section>"
    else:
        raw_section = (
            "<section class='card muted'><h2>2. Den tin hieu Camera &amp; Bac si Xe do / Xe chay</h2>"
            "<p>Chua truyen thu muc <code>data/sequence_01..04</code> tren may nay, nen chi hien thi ke hoach luot mo anh tu <code>ket-qua/</code>. "
            "Khi chay cung <code>--data data</code> tren may co du lieu giai nen, luoi 20 frame &times; 3 camera va quet do tre f+2 se tu dong hien thi tai day.</p></section>"
        )

    zip_section = ""
    if zips_built:
        zrows = "".join(
            f"<tr><td>{z['seq']}</td><td>{z['kept']}/{z['total']}</td><td><code>{html.escape(z['zip'] or '— (sach)')}</code></td></tr>"
            for z in zips_built
        )
        zip_section = (
            "<section class='card'><h2>3. Dong goi Task CVAT chi chua frame nghi ngo</h2>"
            "<table><thead><tr><th>Sequence</th><th>Frame giu lai</th><th>File zip ngoai repo</th></tr></thead>"
            f"<tbody>{zrows}</tbody></table></section>"
        )

    pct_frame_saved = round(100.0 * (1.0 - router["total_router_frames"] / 80.0), 1)
    doc = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<title>CVAT Audit Cockpit · Nhom N04 · Day 27</title>
<style>
  body {{ font-family: "Segoe UI", Arial, sans-serif; margin: 24px; background: #0f172a; color: #e2e8f0; line-height: 1.45; }}
  h1, h2, h3 {{ color: #f8fafc; margin-top: 0; }}
  .kpi-grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; margin-bottom: 20px; }}
  .kpi {{ background: #1e293b; border: 1px solid #334155; border-radius: 10px; padding: 14px 16px; }}
  .kpi .num {{ font-size: 28px; font-weight: 700; color: #38bdf8; }}
  .kpi .lbl {{ font-size: 13px; color: #94a3b8; }}
  .card {{ background: #1e293b; border: 1px solid #334155; border-radius: 10px; padding: 18px; margin-bottom: 18px; }}
  .muted {{ color: #cbd5e1; }}
  table {{ width: 100%; border-collapse: collapse; margin-top: 10px; font-size: 13px; }}
  th, td {{ border: 1px solid #334155; padding: 7px 9px; text-align: left; }}
  th {{ background: #0f172a; color: #cbd5e1; }}
  code {{ background: #0f172a; padding: 2px 5px; border-radius: 4px; color: #7dd3fc; }}
  .badge {{ background: #1d4ed8; color: #eff6ff; padding: 2px 7px; border-radius: 999px; font-size: 12px; }}
  .diag {{ font-weight: 600; color: #fbbf24; }}
  .scroll {{ overflow-x: auto; }}
  .tl-green {{ background: #14532d; color: #dcfce7; text-align: center; }}
  .tl-yellow {{ background: #713f12; color: #fef9c3; text-align: center; }}
  .tl-red {{ background: #7f1d1d; color: #fee2e2; font-weight: 700; text-align: center; }}
</style>
</head>
<body>
  <h1>CVAT Audit Cockpit &middot; Nhom N04 &middot; Day 27</h1>
  <p>Nguong khoa: <code>calib_deg={thresholds['calib_deg']}</code>, <code>moving_px={thresholds['moving_px']}</code>, <code>size_cv={thresholds['size_cv']}</code>, <code>yaw_jump_deg={thresholds['yaw_jump_deg']}</code>, <code>v_max_car_ms={thresholds['v_max_car_ms']}</code>, <code>no_support_frames={thresholds['no_support_frames']}</code>.</p>

  <div class="kpi-grid">
    <div class="kpi"><div class="num">{len(flags)}</div><div class="lbl">Tong co tren seq 01-04</div></div>
    <div class="kpi"><div class="num">{router['total_router_frames']}/80</div><div class="lbl">Frame can xem (giam {pct_frame_saved}%)</div></div>
    <div class="kpi"><div class="num">{router['total_router_views']}/30</div><div class="lbl">Luot toi uu xac nhan du 8 co</div></div>
    <div class="kpi"><div class="num">{router['total_logged_views']}/30</div><div class="lbl">Luot da ghi trong audit_log.csv</div></div>
  </div>

  <section class="card">
    <h2>1. Bo dinh tuyen luot mo anh (Audit Budget Router)</h2>
    <table>
      <thead><tr><th>Sequence</th><th>Co</th><th>Frame bi co</th><th>Frame can mo (sau dinh tuyen)</th><th>Luot toi uu</th><th>Da ghi audit_log</th></tr></thead>
      <tbody>{''.join(seq_rows_html)}</tbody>
    </table>
    <h3 style="margin-top:16px">Danh sach {router['total_router_views']} luot de xuat uu tien (tuan thu &le; 3/track, &le; 10/seq, &le; 30 tong)</h3>
    <table>
      <thead><tr><th>#</th><th>Seq</th><th>Frame</th><th>Track</th><th>Cam</th><th>Luat</th><th>Ly do dinh tuyen</th></tr></thead>
      <tbody>{''.join(plan_rows_html)}</tbody>
    </table>
  </section>

  {raw_section}
  {zip_section}
</body>
</html>
"""
    out_path.write_text(doc, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=REPO_ROOT / "data", help="Thu muc chua sequence_01..04")
    parser.add_argument("--ket-qua", type=Path, default=REPO_ROOT / "ket-qua", help="Thu muc ket-qua/")
    parser.add_argument("--out", type=Path, default=REPO_ROOT / "ket-qua/tinh-nang/cockpit_report.html")
    parser.add_argument("--build-flagged-zips", type=Path, help="Tuy chon: thu muc NGOAI repo de xuat zip chi chua frame nghi ngo")
    args = parser.parse_args()

    thresholds = load_thresholds(args.ket_qua)
    flags = load_flags(args.ket_qua)
    health = load_health(args.ket_qua)
    audit_rows = load_audit_log(args.ket_qua)

    router = build_router_plan(flags, health, thresholds, audit_rows)
    raw_analysis = analyze_raw_sequences(args.data, thresholds)
    zips_built = build_flagged_zips(args.data, flags, args.build_flagged_zips) if (args.build_flagged_zips and raw_analysis) else None

    render_html_report(args.out, thresholds, flags, router, raw_analysis, zips_built)

    print(f"=== CVAT Audit Cockpit · N04 (seq 01-04, khong cham sequence_05) ===")
    print(f"Co phat hien: {len(flags)} | Frame can duyet: {router['total_router_frames']}/80 | Luot toi uu: {router['total_router_views']}/30 | Da ghi audit_log: {router['total_logged_views']}/30")
    for seq in PRACTICE_SEQS:
        st = router["seq_stats"][seq]
        print(f"  {seq}: {st['flags_count']} co | {st['router_frames']}/20 frame {st['router_frame_list']} | {st['router_views']} luot toi uu (da ghi {st['logged_views']})")
    if raw_analysis:
        print("Den tin hieu & Bac si xe do/chay:")
        for seq, info in raw_analysis["sequences"].items():
            parts = [f"{cam}={cs['diagnosis']}({cs['static_med_px']}/{cs['moving_med_px']}px)" for cam, cs in info["cam_summary"].items()]
            print(f"  {seq}: " + " | ".join(parts))
        for lg in raw_analysis["lag_scans"]:
            print(f"  Lag {lg['seq']}/{lg['cam']} f{lg['from']}-{lg['to']}: f={lg['medians'][0]}px, f+1={lg['medians'][1]}px, f+2={lg['medians'][2]}px ({lg['best_counts'][2]}/{lg['pairs']} cap tot nhat o f+2)")
    else:
        print(f"Luu y: Khong tim thay {args.data}/sequence_01..04 -> chay che do ket-qua/ (bo qua den tin hieu tho).")
    print(f"-> Da xuat bao cao: {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
