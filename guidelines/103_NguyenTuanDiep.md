# Guideline Thành viên 103 (P3) — Nguyễn Tuấn Điệp

- **Họ tên:** Nguyễn Tuấn Điệp
- **GitHub:** `@diepnguyentuan`
- **MSSV:** `2A202603057`
- **ID nội bộ:** `103` · **Bí danh (`reviewer`):** `P3`
- **Mã nhóm:** `N04` · **SEED:** `004`
- **Vai trò:** **Trưởng QC (`qc6.csv`, `decision.md`) · Thiết kế 5 Slide (`present.pdf`)** *(+ tùy chọn điểm cộng `cvat_features.md`)*
- **Máy CVAT phụ trách:** `sequence_03`

---

## Danh sách tệp bạn sở hữu (chỉ mình bạn chỉnh & commit)

1. `ket-qua/qc6.csv` — Phiếu QC 6 (đủ các dòng `camera × sequence` cho `sequence_01..05 × cam01/03/05`).
2. `ket-qua/decision.md` — Quyết định bàn giao theo đơn vị nhỏ nhất (`Release / Hold / Rework`), có con số & điều kiện rõ ràng.
3. `ket-qua/present.pdf` — 5 slide trình bày (tuyệt đối **không dán ảnh dữ liệu / ảnh chụp CVAT**).
4. `report/team/2A202603057_NguyenTuanDiep.md` — Báo cáo cá nhân + 3 câu Exit ticket.
5. *(Tùy chọn cộng tối đa +10đ nếu xong sớm trước phút 115)*: `ket-qua/cvat_features.md` và mã nguồn trong `ket-qua/tinh-nang/`.

> **Không sửa trực tiếp** `TEAM.md`, `thresholds.yaml`, `flags_01..04.csv` (của Bảo `101`) và `audit_log.csv`, `check_report.md` (của Khanh `102`).

---

## Giai đoạn 0 · Chuẩn bị trước buổi (SONG SONG sau khi Bảo mời collaborator)

1. Chấp nhận lời mời collaborator từ `@baobao201`, clone repo nhóm về máy bằng HTTPS.
2. Cài phụ thuộc & kiểm máy (PowerShell tại gốc repo):

```powershell
python -m pip install -r requirements.txt
python check_setup.py
```

3. Kiểm tra CVAT local tại `http://localhost:8080` đang ở bản **`≥ 2.84.0`**. Nếu bản cũ hơn, chạy trên Git Bash / WSL: `bash scripts/upgrade_cvat.sh <thư-mục-cvat>`.

---

## Chặng T1 · Ba nhân chứng & Dựng sẵn CVAT `seq03` (Phút 0–15)

- **Chế độ:** **SONG SONG** với Bảo & Khanh ở bước 1–2; phút 10–15 qua xem chung `seq01` với Bảo.

### Bước 1 (Phút 0–5): Giải nén dữ liệu & kiểm tra môi trường
Giải nén `day27_practice.zip` của Coach vào thư mục `data/` (đã nằm trong `.gitignore`), rồi chạy:

```powershell
python check_setup.py --data data --cvat-url http://localhost:8080
```

### Bước 2 (Phút 5–10 — SONG SONG): Đóng gói & đẩy `sequence_03` lên CVAT local
- **File zip (ngoài repo):** `../d27-cvat/seq03.zip`
- **Tên Task CVAT:** `D27-N04-seq03`

```powershell
$env:CVAT_PASSWORD = Read-Host -AsSecureString "Nhap mat khau CVAT" | ForEach-Object { [Runtime.InteropServices.Marshal]::PtrToStringAuto([Runtime.InteropServices.Marshal]::SecureStringToBSTR($_)) }

python scripts/build_cvat_task.py --seq data/sequence_03 --out ../d27-cvat/seq03.zip
python scripts/push_cvat_labels.py create --seq data/sequence_03 --zip ../d27-cvat/seq03.zip --group N04 --host http://localhost:8080 --user <tai-khoan-cvat-cua-ban>
```

### Bước 3 (Phút 10–15 — ĐỢI BẢO xong `seq01`): Xem frame 0 cùng nhóm
- Cùng Bảo & Khanh nhìn frame 0 của `D27-N04-seq01` trên máy Bảo để chốt mục **T1** trong `TEAM.md`.

---

## Chặng T2 · Phân tích phân bố & Đề xuất 3 ngưỡng (Phút 15–40)

- **Phụ thuộc:** **ĐỢI BẢO** chạy `labkit --health` (~phút 17) rồi chạy `git pull --rebase origin main`.
- **Chế độ:** **SONG SONG** với Khanh (`102`).

### Bước 1 (Phút 17–32): Đọc `track_health_01.csv` và `track_health_03.csv`
Pull file mới nhất:

```powershell
git pull --rebase origin main
```

Mở `ket-qua/track_health_01.csv` và `ket-qua/track_health_03.csv`, phân tích phân bố và đề xuất cho Bảo (`101`) **3 ngưỡng** kèm con số cụ thể:
1. **`calib_min_frames`** (mặc định `3`): Cần bao nhiêu frame liên tiếp vượt 0,5° (~9 px) để tránh nhiễu 1–2 frame lẻ?
2. **`moving_px`** (mặc định `6.0`): Dựa vào cột `speed_ms` và `median_residual_px`, độ lệch trung vị giữa xe chạy và xe đỗ ở mức nào thì tách rõ lỗi đồng bộ?
3. **`no_support_frames`** (mặc định `3`): Cần bao nhiêu frame liên tiếp < 10 điểm LiDAR để tách box ma (ghost) khỏi bị che khuất thoáng qua (1–2 frame)?
*(Lưu ý thêm cho Bảo: `moving_speed_ms: 1.0` dùng để tách xe đỗ vs xe chạy — kiểm tra xem cột `speed_ms` có tách sạch hai nhóm tại `1.0 m/s` không.)*

### Bước 2 (Phút 32): Gửi đề xuất cho Bảo chốt `thresholds.yaml`
Gửi tin nhắn cho Bảo đúng định dạng `# lý do:` để Bảo ghép nhanh vào `ket-qua/thresholds.yaml`.

---

## Chặng T3 · Soi cờ `sequence_03` & Nháp QC 6 (Phút 40–80)

- **Phụ thuộc:** **ĐỢI BẢO** chạy `fusion_checks_l2.py` (~phút 42) rồi chạy `git pull --rebase origin main`.
- **Lưu ý:** Trong T3 bạn **chưa cần commit** `qc6.csv` hay `decision.md` (chờ sau tag `lock-d27` ở T4–T5), nhưng nên ghi nháp trước trong `local/` để vào T5 chốt cực nhanh!

### Bước 1 (Phút 42): Pull `flags_01..04.csv`

```powershell
git pull --rebase origin main
```

### Bước 2 (Phút 42–75 — SONG SONG): Soi cờ trên `D27-N04-seq03`
1. Mở CVAT `D27-N04-seq03`, phối hợp với Bảo (`seq01`) & Khanh (`seq02/04`) để cả nhóm kiểm **≥ 3 cờ cho mỗi luật** (hoặc tất cả nếu ít hơn).
2. **LUẬT CỨNG KHI MỞ ẢNH CVAT:**
   - **Trước khi mở ảnh mới:** Hỏi Khanh (`102`) xác nhận còn quỹ trong 30 lượt.
   - **Ngay sau khi xem xong:** Gửi cho Khanh đúng 7 trường để Khanh ghi vào `ket-qua/audit_log.csv`:
     `sequence_03, <frame>, <track_id>, <cam01|cam03|cam05>, P3, "<lý do mở>", "<phát hiện cụ thể có số px/mô tả>"`
   - **Báo ngay cho Bảo (`101`)** điền `checked=yes`, `correct=yes|no` vào `ket-qua/flags_03.csv`.
3. **Nháp QC song song:** Trong lúc chờ hoặc soi xong `seq03`, mở file nháp trong `local/nhap_qc.md` ghi lại danh sách lỗi đã xác nhận theo từng `sequence_01..04 × cam01/03/05` (họ lỗi, khoảng frame, mã nguyên nhân gốc `LBL/MDL/SNS/PRC`).
   - *(Nếu có ý định làm điểm cộng Xưởng tính năng CVAT, ghi luôn 2–3 dòng "chỗ đau khi dùng CVAT" kèm số click/giây vào nháp.)*

---

## Chặng T4 · Khởi tạo `qc6.csv` & `decision.md` cho `seq01..04` (Phút 80–95)

- **Chế độ:** **SONG SONG** trong lúc Bảo gắn tag `lock-d27` và chạy `sequence_05`.
- Sau khi Bảo báo đã push `lock-d27`, chạy lệnh copy template vào `ket-qua/`:

```powershell
git pull --rebase origin main
Copy-Item templates\qc6.csv, templates\decision.md ket-qua\
```

Điền trước 12 dòng đầu của `ket-qua/qc6.csv` (`sequence_01..04 × cam01, cam03, cam05`) và bảng quyết định trong `ket-qua/decision.md` cho `sequence_01..04`, chừa sẵn 3 dòng cuối cho `sequence_05`.

---

## Chặng T5 · Hoàn thiện `qc6.csv`, `decision.md`, 5 Slide `present.pdf` & Báo cáo cá nhân (Phút 95–135)

- **Phụ thuộc:**
  - Pull `ket-qua/flags_holdout.csv` từ Bảo (~phút 85–95) để điền nốt 3 dòng `sequence_05` vào `qc6.csv` và `decision.md`.
  - Nhận số liệu Slide 1 & 4 từ Bảo (`101`) và Slide 2 & 3 từ Khanh (`102`) (~phút 110–115).
- **MỐC CỨNG PHÚT 128:** Push toàn bộ file của bạn để Bảo chạy `--checkpoint submit` lúc phút 128–135!

### Bước 1 (Phút 95–110): Chốt `ket-qua/qc6.csv` và `ket-qua/decision.md` (15đ rubric)
Pull `flags_holdout.csv` và `check_report.md` mới nhất:

```powershell
git pull --rebase origin main
```

**Quy tắc bắt buộc của `ket-qua/qc6.csv` (kiểm chặt bởi `labkit --checkpoint submit`):**
- Cột chuẩn: `seq,cam,calib_step_frame,sync_signature,flags_confirmed,flags_false,main_root_cause,verdict,condition`
- `verdict`: **chỉ được ghi** `Release`, `Hold`, hoặc `Rework` (viết đúng chữ hoa đầu).
- `sync_signature`: **chỉ được ghi** `co`, `khong`, hoặc `chua_kiem` (không dấu).
- `main_root_cause`:
  - Nếu `Rework` hoặc (`Hold` đã kiểm): **bắt buộc** 1 trong 4 mã `LBL`, `MDL`, `SNS`, `PRC`:
    - Calibration → `SNS`
    - Đồng bộ thời gian → `SNS` hoặc `PRC`
    - Box ma (ghost / `no_support`) → `LBL` hoặc `MDL`
    - Lỗi cuboid / size drift / yaw flip / ID swap → `LBL`
  - Nếu `Hold` và `sync_signature=chua_kiem`: để trống hoặc ghi `chua_kiem`.
- `condition`: **Mọi dòng `Hold` hoặc `Rework` BẮT BUỘC có `condition` không được để trống!** (Ví dụ: *"Hiệu chỉnh lại ngoại tham số cam03 từ frame 8 và kiểm chứng độ lệch xe đỗ < 0.5 deg"*).
- **Đơn vị nhỏ nhất đúng** trong `ket-qua/decision.md`: Ghi rõ *"Rework cam03 từ frame 8 (lệch 14 px)"* tốt hơn là *"Hold cả sequence 02"*. Mỗi nhận định phải có **ít nhất 1 con số**.

### Bước 2 (Phút 110–122): Dựng 5 Slide & xuất `ket-qua/present.pdf` (10đ rubric)
Dựng bằng PowerPoint / Google Slides / Canva (mỗi kết luận gắn 1 con số, **TUYỆT ĐỐI KHÔNG dán ảnh camera hay ảnh chụp CVAT**, chỉ dùng bảng, biểu đồ, sơ đồ):
1. **Slide 1 (Bảo trình bày):** 6 ngưỡng trong `thresholds.yaml` và lý do từ phân bố `track_health_01..04.csv`.
2. **Slide 2 (Khanh trình bày):** 1 cờ đúng + 1 cờ sai kèm số liệu + bảng Precision `đúng/đã xem`.
3. **Slide 3 (Khanh trình bày):** Phân biệt Calibration vs Đồng bộ thời gian (bảng số px xe đỗ vs xe chạy).
4. **Slide 4 (Bảo trình bày):** Kết quả hold-out `sequence_05` (`flags_holdout.csv` chạy 1 lần sau `lock-d27`).
5. **Slide 5 (Điệp trình bày):** Bảng Quyết định bàn giao (`Release / Hold / Rework`) theo đơn vị nhỏ nhất + Điều kiện mở khóa.

Xuất file PDF lưu đúng tên: **`ket-qua/present.pdf`**.

### Bước 3 (Phút 122–128): Viết báo cáo cá nhân & Push

```powershell
Copy-Item report\team\MSSV_HoTen.md report\team\2A202603057_NguyenTuanDiep.md
```

Điền đầy đủ 4 mục (**xóa hết `HoVaTen-MSSV` và mọi dấu `...`**):
- **Mục 1:** Họ tên `Nguyễn Tuấn Điệp`, MSSV `2A202603057`, Email cá nhân, Bí danh `P3 (ID 103) — Trưởng QC & Thiết kế Slide`.
- **Mục 2:** Ngưỡng đề xuất (`calib_min_frames`/`moving_px`/`no_support_frames`), 1 cờ đã xem trên `sequence_03`, 1 lần đổi ý, dấu hiệu tin nhất tách calib vs sync.
- **Mục 3:** `ket-qua/qc6.csv`, `ket-qua/decision.md`, `ket-qua/present.pdf`.
- **Mục 4:** Trả lời đầy đủ **3 câu Exit ticket** (5 điểm rubric!).

Commit & push đúng phút 128:

```powershell
git add ket-qua/qc6.csv ket-qua/decision.md ket-qua/present.pdf report/team/2A202603057_NguyenTuanDiep.md
git commit -m "T5: chot qc6, decision, present.pdf va bao cao ca nhan 2A202603057"
git pull --rebase origin main
git push origin main
```

Báo ngay cho Bảo: *"Điệp đã push xong `qc6.csv`, `decision.md`, `present.pdf` và báo cáo cá nhân!"*

---

## Phần Tùy chọn (+10 điểm cộng · chỉ làm khi phần chính xong sớm)

Nếu hoàn thiện `qc6.csv` & `decision.md` trước phút 110:
1. Copy mẫu: `Copy-Item templates\cvat_features.md ket-qua\cvat_features.md`.
2. Ghi ≥ 3 thẻ tính năng gắn với lỗi thật / chỗ đau thật khi dùng CVAT (xem [ngay-27/nang-cao-cvat.md](../ngay-27/nang-cao-cvat.md)).
3. Chọn 1 thẻ dễ làm nhanh (như ⭐ **Đèn tín hiệu camera** hoặc ⭐ **Khóa kích thước**), đặt script vào `ket-qua/tinh-nang/` chạy được trên `sequence_01..04` bằng ≤ 5 dòng lệnh và ghi số đo trước/sau.

---

## Chặng T6 · Trình bày & Nộp LMS (Phút 135–180)

1. **Trình bày (phần của bạn ~2 phút):** Trình bày **Slide 5** (Quyết định bàn giao theo đơn vị nhỏ nhất & Điều kiện) và demo 2 phút phần điểm cộng (nếu có làm), sẵn sàng mở CVAT local `D27-N04-seq03` nếu Coach hỏi.
2. **Nộp LMS:** Tự đăng nhập LMS cá nhân và nộp URL fork công khai của nhóm trước hạn `GMT+7`.
