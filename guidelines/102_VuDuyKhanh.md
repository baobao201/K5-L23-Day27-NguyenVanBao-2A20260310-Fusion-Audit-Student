# Guideline Thành viên 102 (P2) — Vũ Duy Khanh

- **Họ tên:** Vũ Duy Khanh
- **GitHub:** `@o0DzeroK0o`
- **MSSV:** `2A202603142`
- **ID nội bộ:** `102` · **Bí danh (`reviewer`):** `P2`
- **Mã nhóm:** `N04` · **SEED:** `004`
- **Vai trò:** **Trưởng nhật ký (`audit_log.csv`) · Báo cáo Bộ kiểm tra (`check_report.md`)**
- **Máy CVAT phụ trách:** `sequence_02` và `sequence_04`

---

## Danh sách tệp bạn sở hữu (chỉ mình bạn chỉnh & commit)

1. `ket-qua/audit_log.csv` — **NGƯỜI DUY NHẤT ĐƯỢC GHI** để giữ chuẩn quỹ 30 lượt mở ảnh cho cả nhóm!
2. `ket-qua/check_report.md` — Bảng Precision (`đúng/đã xem`) + phân biệt Calibration vs Đồng bộ (kèm số px xe đỗ / xe chạy).
3. `report/team/2A202603142_VuDuyKhanh.md` — Báo cáo cá nhân + 3 câu Exit ticket.

> **Không sửa trực tiếp** `TEAM.md`, `thresholds.yaml`, `flags_01..04.csv` (của Bảo `101`), `qc6.csv`, `decision.md` (của Điệp `103`), và `group_report.md`, `present.pdf`, `cvat_features.md` (của Kiên `104`).

---

## Giai đoạn 0 · Chuẩn bị trước buổi (SONG SONG sau khi Bảo mời collaborator)

1. Chấp nhận lời mời collaborator từ `@baobao201`, clone repo nhóm về máy bằng HTTPS.
2. Cài phụ thuộc & kiểm máy (PowerShell tại gốc repo):

```powershell
python -m pip install -r requirements.txt
python check_setup.py
```

3. Kiểm tra CVAT local tại `http://localhost:8080` đang ở bản **`≥ 2.84.0`** (cần để chiếu cuboid 3D lên ảnh camera). Nếu bản cũ hơn, chạy trên Git Bash / WSL: `bash scripts/upgrade_cvat.sh <thư-mục-cvat>`.

---

## Chặng T1 · Ba nhân chứng & Dựng sẵn CVAT `seq02`, `seq04` (Phút 0–15)

- **Chế độ:** **SONG SONG** với Bảo & Điệp ở bước 1–2; phút 10–15 qua xem chung `seq01` với Bảo.

### Bước 1 (Phút 0–5): Giải nén dữ liệu & kiểm tra môi trường
Giải nén `day27_practice.zip` của Coach vào thư mục `data/` (đã nằm trong `.gitignore`), rồi chạy:

```powershell
python check_setup.py --data data --cvat-url http://localhost:8080
```

### Bước 2 (Phút 5–12 — SONG SONG): Đóng gói & đẩy `sequence_02` và `sequence_04` lên CVAT local
Làm xong sớm ở T1 giúp cả nhóm **không phải đợi** khi vào T3!
- **File zip (ngoài repo):** `../d27-cvat/seq02.zip` và `../d27-cvat/seq04.zip`
- **Tên Task CVAT:** `D27-N04-seq02` và `D27-N04-seq04`

```powershell
$env:CVAT_PASSWORD = Read-Host -AsSecureString "Nhap mat khau CVAT" | ForEach-Object { [Runtime.InteropServices.Marshal]::PtrToStringAuto([Runtime.InteropServices.Marshal]::SecureStringToBSTR($_)) }

python scripts/build_cvat_task.py --seq data/sequence_02 --out ../d27-cvat/seq02.zip
python scripts/push_cvat_labels.py create --seq data/sequence_02 --zip ../d27-cvat/seq02.zip --group N04 --host http://localhost:8080 --user <tai-khoan-cvat-cua-ban>

python scripts/build_cvat_task.py --seq data/sequence_04 --out ../d27-cvat/seq04.zip
python scripts/push_cvat_labels.py create --seq data/sequence_04 --zip ../d27-cvat/seq04.zip --group N04 --host http://localhost:8080 --user <tai-khoan-cvat-cua-ban>
```

### Bước 3 (Phút 10–15 — ĐỢI BẢO xong `seq01`): Xem frame 0 cùng nhóm
- Cùng Bảo & Điệp nhìn frame 0 của `D27-N04-seq01` trên máy Bảo để chốt mục **T1** trong `TEAM.md`.

---

## Chặng T2 · Phân tích phân bố & Đề xuất 3 ngưỡng (Phút 15–40)

- **Phụ thuộc:** **ĐỢI BẢO** chạy `labkit --health` (~phút 17) rồi chạy `git pull --rebase origin main`.
- **Chế độ:** **SONG SONG** với Điệp (`103`).

### Bước 1 (Phút 17–32): Đọc `track_health_02.csv` và `track_health_04.csv`
Pull file mới nhất:

```powershell
git pull --rebase origin main
```

Mở `ket-qua/track_health_02.csv` và `ket-qua/track_health_04.csv` (có thể xem bằng Excel / VS Code / Python), phân tích phân bố và đề xuất cho Bảo (`101`) **3 ngưỡng** kèm con số cụ thể:
1. **`size_cv`** (mặc định `0.05`): Xem cột `size_cv` — đa số track bình thường nằm dưới bao nhiêu, các track ngoại lai nằm ở mức nào?
2. **`yaw_jump_deg`** (mặc định `120`): Xem cột `max_yaw_jump_deg` — đa số track nhảy góc bao nhiêu độ, track lật hướng nhảy bao nhiêu (~180°)?
3. **`v_max_car_ms`** (mặc định `50`): Xem cột `speed_ms` — vận tốc tối đa của xe thật là bao nhiêu, giá trị bất thường (ID swap) nhảy vọt lên mức nào?

### Bước 2 (Phút 32): Gửi đề xuất cho Bảo chốt `thresholds.yaml`
Gửi tin nhắn cho Bảo đúng định dạng `# lý do:` để Bảo ghép nhanh vào `ket-qua/thresholds.yaml`, ví dụ:
- `size_cv: 0.05  # lý do: .../... track có size_cv < ..., các track ngoại lai là ...`
- `yaw_jump_deg: 120  # lý do: ...`
- `v_max_car_ms: 50  # lý do: ...`

---

## Chặng T3 · Điều phối quỹ 30 lượt, Soi cờ `seq02/04` & Viết `check_report.md` (Phút 40–80)

- **Phụ thuộc:** **ĐỢI BẢO** chạy `fusion_checks_l2.py` (~phút 42) rồi chạy `git pull --rebase origin main`.
- **MỐC CỨNG PHÚT 75:** Bạn **PHẢI push** `ket-qua/audit_log.csv` và `ket-qua/check_report.md` lúc **phút 75** để Bảo kịp chạy `--checkpoint flags` và gắn tag `lock-d27` lúc phút 80!

### Bước 1 (Phút 42): Pull `flags_01..04.csv`, `audit_log.csv`, `check_report.md`

```powershell
git pull --rebase origin main
```

### Bước 2 (Phút 42–72 — SONG SONG + ĐIỀU PHỐI QUỸ 30 LƯỢT):
1. **Nhiệm vụ Trưởng nhật ký (`ket-qua/audit_log.csv`) — RẤT QUAN TRỌNG (20đ rubric):**
   - **Kiểm soát 3 giới hạn cứng:**
     - Tổng số dòng dữ liệu trong `audit_log.csv`: **≤ 30 lượt** (nên giữ khoảng **22–25 lượt** cho `seq01..04` để chừa **5–8 lượt** cho `sequence_05` ở T4!).
     - Mỗi `(seq, track_id)`: **≤ 3 lượt**.
     - Mỗi `seq`: **≤ 10 lượt**.
   - **Mọi dòng phải đủ 7 cột không bỏ trống:**
     `seq,frame,track_id,cam,reviewer,reason,finding`
     - `reviewer`: ghi `P1` (Bảo), `P2` (Khanh), `P3` (Điệp), `P4` (Kiên).
     - Ví dụ 1 dòng chuẩn:
       `sequence_02,8,12,cam03,P2,"xac nhan co calib_step","hinh chieu lech phai ~14 px o ca xe do va xe chay"`
   - *(Mẹo: xem lại cùng bộ `(seq, frame, cam)` đã mở trước đó KHÔNG tốn thêm lượt.)*
2. **Soi cờ trên máy bạn (`D27-N04-seq02` và `D27-N04-seq04`):**
   - Xem ít nhất 3 cờ cho mỗi luật xuất hiện trên `seq02` và `seq04` (phối hợp với Bảo ở `seq01` và Điệp ở `seq03` để tổng cả nhóm đạt **≥ 3 cờ/luật**).
   - Mỗi cờ soi xong: tự ghi 1 dòng vào `ket-qua/audit_log.csv` (`reviewer=P2`) và **báo ngay cho Bảo (`101`)** điền `checked=yes`, `correct=yes|no` vào `flags_02.csv` / `flags_04.csv`.

### Bước 3 (Phút 65–75): Hoàn thiện `ket-qua/check_report.md` & Push trước phút 75
Mở `ket-qua/check_report.md` và điền đầy đủ:
1. **Bảng Precision cho cả 6 luật** (`calib_step`, `moving_only`, `size_plausible`, `size_drift`, `implied_speed`, `no_support`):
   - Cột `Precision (đúng/đã xem)` viết dạng phân số **`đúng/đã xem`** (ví dụ `3/4`), **không** viết phần trăm khi mẫu nhỏ.
2. **Mục `Sequence sạch (nếu có) và ngưỡng đã chỉnh vì nó`:**
   - Nếu có sequence không có cờ nào, **bắt buộc nhắc tới** và giải thích ngưỡng có quá lỏng không, hoặc ghi rõ nhóm đã chỉnh ngưỡng nào vì nó (+4đ rubric).
3. **Mục `Phân biệt đồng bộ và calibration` (+8đ rubric):**
   - Ghi rõ số px trung vị của **xe đỗ** vs **xe chạy** trên đúng `cam`, `track_id`, khoảng `frame`:
     - *Calibration (`calib_step`):* cả xe đỗ lẫn xe chạy đều lệch xấp xỉ nhau (0,5° ≈ 9 px tại tâm ảnh).
     - *Đồng bộ (`moving_only`):* xe đỗ khớp (~1–2 px), xe chạy lệch rõ và tăng theo tốc độ.

Chạy kiểm tra cục bộ và **push đúng phút 75**:

```powershell
git add ket-qua/audit_log.csv ket-qua/check_report.md
git commit -m "T3: cap nhat audit_log va check_report truoc lock-d27"
git pull --rebase origin main
git push origin main
```

Báo ngay cho Bảo: *"Đã push `audit_log.csv` và `check_report.md`, Bảo pull để gắn tag `lock-d27`!"*

---

## Chặng T4 · Hỗ trợ Hold-out `sequence_05` (Phút 80–95)

- **Chế độ:** **SONG SONG** trong lúc Bảo chạy `sequence_05`.
1. Nếu Bảo mở ảnh CVAT của `sequence_05` (dùng phần quỹ còn lại trong 30 lượt), bạn tiếp tục **ghi bổ sung các lượt đó vào `ket-qua/audit_log.csv`** (đảm bảo tổng ≤ 30, mỗi seq ≤ 10, mỗi track ≤ 3).
2. Bắt đầu tạo sẵn file báo cáo cá nhân `report/team/2A202603142_VuDuyKhanh.md` (xem Chặng T5) để tiết kiệm thời gian.

---

## Chặng T5 · Chốt số liệu Slide 2–3 & Báo cáo cá nhân (Phút 95–135)

- **MỐC CỨNG PHÚT 128:** Push toàn bộ file của bạn để Bảo chạy `--checkpoint submit` lúc phút 128–135!

### Bước 1 (Phút 95–110): Gửi số liệu cho Kiên (`104`) làm Slide 2 & Slide 3
Gửi tin nhắn tóm tắt có con số cụ thể từ `check_report.md` và `audit_log.csv` cho **Kiên (`104`)** để ghép vào `ket-qua/present.pdf` và `report/team/group_report.md`:
- **Slide 2:** Chọn **1 cờ đúng** (seq/track/cam/frame + số đo + kết luận) và **1 cờ sai** (seq/track/cam/frame + số đo + vì sao sai) + bảng Precision `đúng/đã xem`.
- **Slide 3:** Bảng so sánh **Calibration vs Đồng bộ** (xe đỗ lệch bao nhiêu px vs xe chạy lệch bao nhiêu px, tại cam nào, từ frame nào).

### Bước 2 (Phút 110–125): Viết báo cáo cá nhân `report/team/2A202603142_VuDuyKhanh.md`

```powershell
Copy-Item report\team\MSSV_HoTen.md report\team\2A202603142_VuDuyKhanh.md
```

Điền đầy đủ 4 mục (**xóa hết `HoVaTen-MSSV` và mọi dấu `...`**):
- **Mục 1:** Họ tên `Vũ Duy Khanh`, MSSV `2A202603142`, Email cá nhân, Bí danh `P2 (ID 102) — Trưởng nhật ký & Báo cáo bộ kiểm tra`.
- **Mục 2:** Ngưỡng đề xuất (`size_cv`/`yaw_jump_deg`/`v_max_car_ms`), 1 cờ đã xem trên `seq02`/`seq04`, 1 lần đổi ý, dấu hiệu tin nhất tách calib vs sync.
- **Mục 3:** `ket-qua/audit_log.csv` (tổng số lượt đã dùng/30), `ket-qua/check_report.md`.
- **Mục 4:** Trả lời đầy đủ **3 câu Exit ticket** (5 điểm rubric!).

### Bước 3 (Phút 125–128): Commit & Push bản cuối

```powershell
git add ket-qua/audit_log.csv ket-qua/check_report.md report/team/2A202603142_VuDuyKhanh.md
git commit -m "T5: chot audit_log, check_report va bao cao ca nhan 2A202603142"
git pull --rebase origin main
git push origin main
```

Báo ngay cho Bảo: *"Khanh đã push xong toàn bộ file T5!"*

---

## Chặng T6 · Trình bày & Nộp LMS (Phút 135–180)

1. **Trình bày (phần của bạn ~2 phút):** Trình bày **Slide 2** (Cờ đúng / Cờ sai kèm số) và **Slide 3** (Tách Calibration vs Đồng bộ bằng xe đỗ / xe chạy), sẵn sàng mở CVAT local `D27-N04-seq02` / `seq04` nếu Coach hỏi.
2. **Nộp LMS:** Tự đăng nhập LMS cá nhân và nộp URL fork công khai của nhóm trước hạn `GMT+7`.
