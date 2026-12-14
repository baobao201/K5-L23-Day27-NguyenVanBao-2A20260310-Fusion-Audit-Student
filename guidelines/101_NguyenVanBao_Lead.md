# Guideline Thành viên 101 (P1 · Lead) — Nguyễn Văn Bảo

- **Họ tên:** Nguyễn Văn Bảo
- **GitHub:** `@baobao201`
- **MSSV:** `2A202603104`
- **ID nội bộ:** `101` · **Bí danh (`reviewer`):** `P1`
- **Mã nhóm:** `N04` · **SEED:** `004`
- **Vai trò:** **Lead · Trưởng guideline · Người chạy lệnh & Git · Điều phối**
- **Máy CVAT phụ trách:** `sequence_01` (T1 & T3) và `sequence_05` (T4 hold-out)

---

## Danh sách tệp bạn sở hữu (chỉ mình bạn chỉnh & commit)

1. `TEAM.md` *(điền mục T1 ở phút 10–15)*
2. `ket-qua/track_health_01.csv`, `ket-qua/track_health_02.csv`, `ket-qua/track_health_03.csv`, `ket-qua/track_health_04.csv`
3. `ket-qua/thresholds.yaml`
4. `ket-qua/flags_01.csv`, `ket-qua/flags_02.csv`, `ket-qua/flags_03.csv`, `ket-qua/flags_04.csv`
5. `ket-qua/flags_holdout.csv`
6. `report/team/group_report.md`
7. `report/team/2A202603104_NguyenVanBao.md` *(báo cáo cá nhân + 3 câu Exit ticket)*

> **Không sửa trực tiếp** `ket-qua/audit_log.csv`, `ket-qua/check_report.md` (của Khanh `102`) và `ket-qua/qc6.csv`, `ket-qua/decision.md`, `ket-qua/present.pdf` (của Điệp `103`).

---

## Giai đoạn 0 · Chuẩn bị trước buổi (Làm trước khi nhóm clone)

1. **Kiểm tra repo GitHub:**
   - Đảm bảo repo đang ở chế độ **Public**.
   - Mời collaborator: `@o0DzeroK0o` (Khanh) và `@diepnguyentuan` (Điệp) quyền **Write**.
   - Coach đã xác nhận nhóm 3 thành viên và tên repo hiện tại `K5-L23-Day27-NguyenVanBao-2A20260310-Fusion-Audit-Student` hợp lệ.
2. **Cài phụ thuộc & kiểm tra môi trường (PowerShell tại gốc repo):**

```powershell
python -m pip install -r requirements.txt
python check_setup.py
```

3. **Kiểm tra CVAT local `http://localhost:8080` (cần bản `≥ 2.84.0`):**
   - Nếu bản cũ hơn, chạy trên Git Bash / WSL: `bash scripts/upgrade_cvat.sh <thư-mục-cvat>`.

---

## Chặng T1 · Ba nhân chứng (Phút 0–15)

- **Chế độ:** **SONG SONG** với Khanh & Điệp ở bước 1–2; sau đó cả nhóm **ĐỢI BẠN** mở `seq01` ở bước 3.

### Bước 1 (Phút 0–5): Giải nén dữ liệu & kiểm tra môi trường
Giải nén `day27_practice.zip` của Coach vào thư mục `data/` (đã nằm trong `.gitignore`), rồi chạy:

```powershell
python check_setup.py --data data --cvat-url http://localhost:8080
```

### Bước 2 (Phút 5–10): Đóng gói & đẩy `sequence_01` lên CVAT local
- **Tên file zip (ngoài repo):** `../d27-cvat/seq01.zip`
- **Tên Task CVAT:** `D27-N04-seq01`

```powershell
# Đặt mật khẩu CVAT tạm thời trong phiên PowerShell (không ghi ra file)
$env:CVAT_PASSWORD = Read-Host -AsSecureString "Nhap mat khau CVAT" | ForEach-Object { [Runtime.InteropServices.Marshal]::PtrToStringAuto([Runtime.InteropServices.Marshal]::SecureStringToBSTR($_)) }

python scripts/build_cvat_task.py --seq data/sequence_01 --out ../d27-cvat/seq01.zip
python scripts/push_cvat_labels.py create --seq data/sequence_01 --zip ../d27-cvat/seq01.zip --group N04 --host http://localhost:8080 --user <tai-khoan-cvat-cua-ban>
```

### Bước 3 (Phút 10–15): Xem frame 0 cùng nhóm & chốt `TEAM.md`
1. Mở job `D27-N04-seq01` trên `http://localhost:8080`, bật hiển thị 3 camera (`cam01`, `cam03`, `cam05`) tại **frame 0**. *(Lượt làm quen này KHÔNG tính vào quỹ 30 lượt).*
2. Cùng Khanh và Điệp xác định:
   - `Xe đỗ track:` ghi `track_id` một xe đỗ và nhận xét khớp/lệch.
   - `Xe chạy track:` ghi `track_id` một xe chạy và nhận xét khớp/lệch.
   - `Nhân chứng đang bất đồng (nếu có):` ghi rõ điểm LiDAR / ảnh / cuboid cái nào lệch nhau.
3. Điền trực tiếp vào mục `## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)` trong `TEAM.md` (xóa hết dấu `...`).
4. Chạy kiểm mốc T1 & push:

```powershell
python -m labkit --checkpoint team
git add TEAM.md
git commit -m "T1: dien TEAM.md va ghi nhan Ba nhan chung"
git pull --rebase origin main
git push origin main
```

---

## Chặng T2 · Sức khỏe track & Chọn ngưỡng (Phút 15–40)

- **Phụ thuộc:** Khanh & Điệp **ĐỢI BẠN** chạy bước 1 (~1 phút), sau đó cả 3 phân tích **SONG SONG** ở bước 2, rồi bạn **ĐỢI KHANH & ĐIỆP** gửi đề xuất để chốt bước 3.

### Bước 1 (Phút 15–17 — chạy ngay để giải phóng Khanh & Điệp): Sinh `track_health_01..04.csv`

```powershell
foreach ($s in "01","02","03","04") {
    python -m labkit --health "sequence_$s"
}
Copy-Item templates\thresholds.yaml ket-qua\thresholds.yaml

git add ket-qua/track_health_01.csv ket-qua/track_health_02.csv ket-qua/track_health_03.csv ket-qua/track_health_04.csv ket-qua/thresholds.yaml
git commit -m "T2: sinh track_health_01..04 va khoi tao thresholds.yaml"
git pull --rebase origin main
git push origin main
```

Báo ngay trên nhóm: *"Đã push `track_health_01..04.csv`, Khanh đọc 02/04, Điệp đọc 01/03!"*

### Bước 2 (Phút 17–32 — SONG SONG): Tổng hợp phân bố
- Bạn đọc tổng quan cả 4 file `ket-qua/track_health_01..04.csv`.
- **Nhận đề xuất từ Khanh (`102`):** `size_cv`, `yaw_jump_deg`, `v_max_car_ms` kèm số liệu.
- **Nhận đề xuất từ Điệp (`103`):** `calib_min_frames`, `moving_px`, `no_support_frames` kèm số liệu.

### Bước 3 (Phút 32–40): Chốt `ket-qua/thresholds.yaml`
- **Quy tắc bắt buộc (để qua `labkit --checkpoint thresholds` và đạt 15/15đ rubric):**
  - `calib_deg: 0.5` — **TUYỆT ĐỐI KHÔNG ĐỔI** (tiêu chí lô).
  - Đủ 6 ngưỡng bắt buộc: `calib_min_frames`, `moving_px`, `size_cv`, `yaw_jump_deg`, `v_max_car_ms`, `no_support_frames` (và điền luôn lý do cho `moving_speed_ms`).
  - Mỗi dòng ngưỡng **phải có `# lý do: <con số từ track_health_01..04.csv>`** trên cùng một dòng! Ví dụ:
    `size_cv: 0.05  # lý do: 38/40 track có size_cv < 0.02, 2 track ngoại lai 0.09 và 0.11`
- Kiểm mốc & push:

```powershell
python -m labkit --checkpoint thresholds
git add ket-qua/thresholds.yaml
git commit -m "T2: chot nguong thresholds.yaml kem ly do tu phan bo"
git pull --rebase origin main
git push origin main
```

---

## Chặng T3 · Chạy bộ kiểm tra, Xác nhận cờ & Gắn tag `lock-d27` (Phút 40–80)

- **MỐC CỨNG PHÚT 80:** Phải push tag `lock-d27` trước khi chạy `sequence_05`!

### Bước 1 (Phút 40–42 — chạy ngay để giải phóng Khanh & Điệp): Sinh `flags_01..04.csv`

```powershell
foreach ($s in "01","02","03","04") {
    python scripts/fusion_checks_l2.py --seq "data/sequence_$s" --thresholds ket-qua/thresholds.yaml --out "ket-qua/flags_$s.csv"
}
Copy-Item templates\audit_log.csv, templates\check_report.md ket-qua\

git add ket-qua/flags_01.csv ket-qua/flags_02.csv ket-qua/flags_03.csv ket-qua/flags_04.csv ket-qua/audit_log.csv ket-qua/check_report.md
git commit -m "T3: sinh flags_01..04 va khoi tao audit_log, check_report"
git pull --rebase origin main
git push origin main
```

Báo ngay trên nhóm để Khanh & Điệp pull về.

### Bước 2 (Phút 42–75 — SONG SONG): Soi cờ `sequence_01` & Cập nhật `flags_01..04.csv`
1. **Phân bổ soi cờ:** Đảm bảo mỗi luật trong 6 luật có **≥ 3 cờ được xem** (hoặc tất cả nếu ít hơn 3). Bạn phụ trách mở CVAT soi các cờ trên **`sequence_01`** (`D27-N04-seq01`).
2. **LUẬT CỨNG KHI MỞ ẢNH CVAT:**
   - **Trước khi mở ảnh mới:** Hỏi Khanh (`102`) xác nhận còn quỹ (≤ 30 tổng, ≤ 3/track, ≤ 10/seq).
   - **Ngay sau khi xem xong:** Gửi cho Khanh đúng 7 trường để Khanh ghi vào `ket-qua/audit_log.csv`:
     `sequence_01, <frame>, <track_id>, <cam01|cam03|cam05>, P1, "<lý do mở>", "<phát hiện cụ thể có số px/mô tả>"`
3. **Cập nhật `ket-qua/flags_01..04.csv`:**
   - Khi bạn, Khanh hoặc Điệp soi xong cờ nào, bạn điền ngay 2 cột cuối của dòng cờ tương ứng trong `ket-qua/flags_0N.csv`:
     - `checked`: `yes`
     - `correct`: `yes` (nếu cờ bắt đúng lỗi thật) hoặc `no` (nếu cờ báo sai / false positive)
   - *(Chỉ dùng giá trị `yes`, `no`, hoặc để trống — viết thường, không viết hoa.)*
4. **Nếu cần chỉnh lại ngưỡng trong T3 (trước phút 75):**
   - Nếu gặp sequence sạch mà cờ báo sai nhiều, thống nhất với nhóm chỉnh lại `ket-qua/thresholds.yaml`, chạy lại `fusion_checks_l2.py`, và **báo Khanh ghi rõ lý do chỉnh ngưỡng vào `ket-qua/check_report.md`** (+4đ rubric).

### Bước 3 (Phút 75–80 — ĐỢI KHANH PUSH): Kiểm mốc `flags` & Gắn tag `lock-d27`
1. Nhắc Khanh (`102`) push `ket-qua/audit_log.csv` và `ket-qua/check_report.md` lúc phút 75.
2. Pull bản mới nhất từ `main` và chạy kiểm mốc:

```powershell
git pull --rebase origin main
python -m labkit --checkpoint flags
```

3. Khi đã sạch lỗi (ngoại trừ cảnh báo 3 MSSV nếu Coach đã duyệt), thực hiện **khóa ngưỡng & gắn tag `lock-d27`** (chạy từng dòng):

```powershell
git add TEAM.md ket-qua
git commit -m "khoa nguong day 27"
git tag lock-d27
git push origin HEAD
git push origin lock-d27
```

---

## Chặng T4 · Sequence kiểm tra hold-out `sequence_05` (Phút 80–95)

- **Phụ thuộc:** Chỉ chạy **SAU KHI** đã push tag `lock-d27` và nhận `day27_holdout_seq05.zip` từ Coach. **TUYỆT ĐỐI KHÔNG SỬA `thresholds.yaml`!**

### Bước 1 (Phút 80–85): Giải nén & chạy ĐÚNG 1 LẦN trên `sequence_05`
Giải nén `day27_holdout_seq05.zip` vào `data/` (tạo ra `data/sequence_05/`), rồi chạy:

```powershell
python scripts/fusion_checks_l2.py --seq data/sequence_05 --thresholds ket-qua/thresholds.yaml --out ket-qua/flags_holdout.csv
python -m labkit --checkpoint holdout

git add ket-qua/flags_holdout.csv
git commit -m "T4: chay holdout sequence_05 sau tag lock-d27"
git pull --rebase origin main
git push origin main
```

Báo ngay cho Khanh & Điệp pull `ket-qua/flags_holdout.csv`.

### Bước 2 (Phút 85–95 — Tùy chọn nếu còn quỹ lượt trong 30 lượt): Xác nhận cờ `sequence_05` trên CVAT
- Nếu Khanh báo còn lượt mở ảnh, đóng gói & đẩy `sequence_05` lên CVAT local:

```powershell
python scripts/build_cvat_task.py --seq data/sequence_05 --out ../d27-cvat/seq05.zip
python scripts/push_cvat_labels.py create --seq data/sequence_05 --zip ../d27-cvat/seq05.zip --group N04 --host http://localhost:8080 --user <tai-khoan-cvat-cua-ban>
```

- Mở `D27-N04-seq05` xác nhận cờ, **nhớ báo Khanh ghi vào `audit_log.csv`** (với `reviewer=P1`) và cập nhật cột `checked/correct` trong `ket-qua/flags_holdout.csv`.

---

## Chặng T5 · Báo cáo nhóm, Báo cáo cá nhân & Khóa bài (Phút 95–135)

- **Chế độ:** **SONG SONG** với Khanh & Điệp từ phút 95–128; phút 128–135 **ĐỢI KHANH & ĐIỆP** push hết để chạy `--checkpoint submit`.

### Bước 1 (Phút 95–115): Gửi số liệu Slide 1 & 4 cho Điệp (`103`) + Viết `report/team/group_report.md`
1. Gửi cho Điệp nội dung ngắn gọn kèm con số cho:
   - **Slide 1:** 6 ngưỡng trong `thresholds.yaml` và lý do từ phân bố `track_health_01..04.csv`.
   - **Slide 4:** Tóm tắt kết quả `sequence_05` (`ket-qua/flags_holdout.csv`): bao nhiêu cờ, camera/track/frame nào, cờ nào đã xác nhận.
2. Mở `report/team/group_report.md` và điền đầy đủ mục 2, 3, 4, 5 (**xóa sạch mọi dấu `...`** để qua `labkit --checkpoint submit`).

### Bước 2 (Phút 115–128): Tạo & viết báo cáo cá nhân
Tạo file `report/team/2A202603104_NguyenVanBao.md` từ mẫu:

```powershell
Copy-Item report\team\MSSV_HoTen.md report\team\2A202603104_NguyenVanBao.md
```

Điền đầy đủ 4 mục (xóa hết `HoVaTen-MSSV` và mọi dấu `...`):
- **Mục 1:** Họ tên `Nguyễn Văn Bảo`, MSSV `2A202603104`, Email cá nhân, Bí danh `P1 (ID 101) — Lead / Trưởng guideline / Người chạy lệnh`.
- **Mục 2:** Ngưỡng đề xuất + số liệu, 1 cờ đã xem trên `sequence_01` (hoặc `05`), 1 lần đổi ý, dấu hiệu tin nhất tách calib vs sync.
- **Mục 3:** Các tệp bạn phụ trách trong `ket-qua/` và `report/team/`.
- **Mục 4:** Trả lời đầy đủ **3 câu Exit ticket** (5 điểm rubric!).

### Bước 3 (Phút 128–135 — ĐỢI KHANH & ĐIỆP PUSH): Kiểm mốc cuối `submit` & Push

```powershell
git add ket-qua/flags_holdout.csv report/team/group_report.md report/team/2A202603104_NguyenVanBao.md
git commit -m "T5: hoan thien group_report va bao cao ca nhan 2A202603104"
git pull --rebase origin main
python -m labkit --checkpoint submit
git status --short
git push origin main
```

**Checklist kiểm tra bắt buộc trước phút 135:**
- [ ] `git status --short` sạch, **không có** `data/`, `.zip`, `.jpg`, `.png`, `.pcd`, `.env`.
- [ ] `python -m labkit --checkpoint submit` không báo thiếu tệp, không báo còn `...`, không vượt 30 lượt `audit_log.csv`.
- [ ] Mở URL repo fork trên trình duyệt **ẩn danh** xem được bình thường.

---

## Chặng T6 · Trình bày & Nộp LMS (Phút 135–180)

1. **Trình bày (phần của bạn ~2 phút):** Trình bày **Slide 1** (Ngưỡng & lý do) và **Slide 4** (Kết quả `sequence_05`), sẵn sàng mở CVAT local `D27-N04-seq01` / `seq05` nếu Coach hỏi minh họa.
2. **Nộp LMS:** Tự đăng nhập LMS cá nhân và nộp URL fork công khai của nhóm trước hạn `GMT+7`.
