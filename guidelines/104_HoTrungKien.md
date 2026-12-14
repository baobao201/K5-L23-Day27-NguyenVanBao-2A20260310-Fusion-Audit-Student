# Guideline Thành viên 104 (P4) — Hồ Trung Kiên

- **Họ tên:** Hồ Trung Kiên
- **GitHub:** `@TrungKien0905`
- **MSSV:** `2A202603090`
- **ID nội bộ:** `104` · **Bí danh (`reviewer`):** `P4`
- **Mã nhóm:** `N04` · **SEED:** `004`
- **Vai trò:** **Điều phối Báo cáo & Trình bày (`group_report.md`, `present.pdf`) · Hỗ trợ Hold-out `seq05` · Chủ trì điểm cộng Xưởng tính năng CVAT (`cvat_features.md`)**

---

## Danh sách tệp bạn sở hữu (chỉ mình bạn chỉnh & commit)

1. `report/team/group_report.md` — Báo cáo tổng hợp nhóm (đọc số liệu từ `ket-qua/` của Bảo, Khanh, Điệp để tổng hợp).
2. `ket-qua/present.pdf` — 5 slide trình bày (tuyệt đối **không dán ảnh camera / ảnh chụp CVAT**, chỉ dùng bảng, biểu đồ, sơ đồ).
3. `report/team/2A202603090_HoTrungKien.md` — Báo cáo cá nhân + 3 câu Exit ticket.
4. *(Điểm cộng tối đa +10đ — có thể làm song song ngay từ T3)*: `ket-qua/cvat_features.md` và mã nguồn trong `ket-qua/tinh-nang/`.

> **Không sửa trực tiếp** `TEAM.md`, `thresholds.yaml`, `flags_01..04.csv`, `flags_holdout.csv` (của Bảo `101`), `audit_log.csv`, `check_report.md` (của Khanh `102`), và `qc6.csv`, `decision.md` (của Điệp `103`).

---

## Giai đoạn 0 · Cài đặt & Clone repo (Làm ngay)

1. Chấp nhận lời mời collaborator từ `@baobao201`, clone repo nhóm về máy bằng HTTPS:

```powershell
git clone https://github.com/baobao201/K5-L23-Day27-NguyenVanBao-2A20260310-Fusion-Audit-Student.git
cd K5-L23-Day27-NguyenVanBao-2A20260310-Fusion-Audit-Student
python -m pip install -r requirements.txt
python check_setup.py
```

2. Giải nén `day27_practice.zip` của Coach vào thư mục `data/` (đã nằm trong `.gitignore`), kiểm tra lại:

```powershell
python check_setup.py --data data
```

*(Nếu bạn cần hỗ trợ mở CVAT local soi `sequence_05` ở T4, bật CVAT `http://localhost:8080` bản `≥ 2.84.0` và kiểm thêm `--cvat-url http://localhost:8080`.)*

---

## Chặng T3 · Làm SONG SONG ngay bây giờ (không cần đợi Bảo/Khanh/Điệp!)

Hiện Bảo (`101`) đã chốt `thresholds.yaml` và sinh `flags_01..04.csv`, Khanh (`102`) đã hoàn thiện phần `seq02/04` trong `audit_log.csv` & `check_report.md`, Điệp (`103`) đang soi `seq03`. Bạn làm **SONG SONG** 3 việc sau:

### Việc 1: Dựng khung 5 Slide chuẩn (`ket-qua/present.pdf`)
Dựng bằng PowerPoint / Google Slides / Canva, **mỗi kết luận bắt buộc gắn ít nhất 1 con số**, **TUYỆT ĐỐI KHÔNG dán ảnh dữ liệu hay ảnh chụp CVAT**:
1. **Slide 1 (Bảo trình bày):** 6 ngưỡng trong `ket-qua/thresholds.yaml` + lý do lấy từ phân bố 41 track (`track_health_01..04.csv`) → **bạn có thể điền sẵn ngay bây giờ từ `ket-qua/thresholds.yaml`!**
2. **Slide 2 (Khanh trình bày):** 1 cờ đúng + 1 cờ sai kèm số đo + bảng Precision `đúng/đã xem` → lấy trước số liệu `seq02/04` từ `ket-qua/check_report.md`, chừa chỗ cập nhật số tổng khi Điệp & Bảo soi xong `seq01/03`.
3. **Slide 3 (Khanh trình bày):** Phân biệt **Calibration vs Đồng bộ thời gian** (bảng so sánh độ lệch px trung vị của xe đỗ vs xe chạy theo từng camera `cam01/03/05`).
4. **Slide 4 (Bảo trình bày):** Kết quả hold-out `sequence_05` (`ket-qua/flags_holdout.csv`) → chừa trống, điền sau khi Bảo chạy T4.
5. **Slide 5 (Điệp trình bày):** Bảng Quyết định bàn giao (`Release / Hold / Rework`) theo đơn vị nhỏ nhất + Điều kiện mở khóa → chừa trống, nhận từ Điệp ở T5.

### Việc 2: Chủ trì điểm cộng **Xưởng tính năng CVAT** (+10đ — chạy trên `sequence_01..04`)
*(Chỉ chạy trên `sequence_01..04`, **tuyệt đối không** chạy trên `sequence_05` trước tag `lock-d27`!)*
1. Copy mẫu:

```powershell
Copy-Item templates\cvat_features.md ket-qua\cvat_features.md
New-Item -ItemType Directory -Force -Path ket-qua\tinh-nang | Out-Null
```

2. Mở [ngay-27/nang-cao-cvat.md](../ngay-27/nang-cao-cvat.md) và điền **≥ 3 thẻ tính năng** vào `ket-qua/cvat_features.md`, gắn với lỗi thật đã phát hiện trong `ket-qua/flags_01..04.csv` (ví dụ: `calib_step` cam03 frame 8–19 seq01, `moving_only` cam05 frame 0–9 seq03, `no_support` track 90 seq04, `size_drift` track 3 seq01).
3. Chọn **1 thẻ gọn và hiệu quả** (gợi ý: ⭐ **Đèn tín hiệu camera** hoặc ⭐⭐ **Bác sĩ xe đỗ / xe chạy** hoặc ⭐⭐ **Máy dò bóng ma**), viết script Python đặt trong `ket-qua/tinh-nang/<ten_script>.py` sao cho Coach chạy lại được trên `data/sequence_01..04` bằng **≤ 5 dòng lệnh**, và ghi rõ **số đo trước / sau có mẫu số** vào `ket-qua/cvat_features.md`.

### Việc 3: Tạo sẵn báo cáo cá nhân `report/team/2A202603090_HoTrungKien.md`

```powershell
Copy-Item report\team\MSSV_HoTen.md report\team\2A202603090_HoTrungKien.md
```

---

## Chặng T4 · Hỗ trợ Hold-out `sequence_05` (Sau khi Bảo push tag `lock-d27`)

- **Phụ thuộc:** **ĐỢI BẢO (`101`)** gắn & push tag `lock-d27` và chạy `ket-qua/flags_holdout.csv`.
- Nếu nhóm còn quỹ lượt trong 30 lượt và cần mở CVAT kiểm `sequence_05` trên máy bạn:

```powershell
python scripts/build_cvat_task.py --seq data/sequence_05 --out ../d27-cvat/seq05.zip
python scripts/push_cvat_labels.py create --seq data/sequence_05 --zip ../d27-cvat/seq05.zip --group N04 --host http://localhost:8080 --user <tai-khoan-cvat>
```

- **LUẬT CỨNG KHI MỞ ẢNH CVAT:** Hỏi Khanh (`102`) duyệt lượt trước; xem xong gửi ngay 7 trường để **duy nhất Khanh** ghi vào `ket-qua/audit_log.csv` với `reviewer=P4`:
  `sequence_05, <frame>, <track_id>, <cam01|cam03|cam05>, P4, "<lý do mở>", "<phát hiện cụ thể có số>"`

---

## Chặng T5 · Chốt `group_report.md`, `present.pdf`, `cvat_features.md` & Báo cáo cá nhân (Phút 95–128)

- **Phụ thuộc (phút 110–115):** Pull bản mới nhất từ `main` để nhận:
  - `ket-qua/flags_holdout.csv` + số liệu Slide 1, 4 từ Bảo (`101`)
  - `ket-qua/audit_log.csv` + `ket-qua/check_report.md` + số liệu Slide 2, 3 từ Khanh (`102`)
  - `ket-qua/qc6.csv` + `ket-qua/decision.md` + nội dung Slide 5 từ Điệp (`103`)
- **MỐC CỨNG PHÚT 128:** Bạn **PHẢI push** tất cả file của mình để Bảo chạy `python -m labkit --checkpoint submit` trước phút 135!

### Bước 1 (Phút 112–122): Hoàn thiện `report/team/group_report.md` và `ket-qua/present.pdf`
1. Pull code mới nhất:

```powershell
git pull --rebase origin main
```

2. Điền đầy đủ Mục 2, 3, 4, 5 trong `report/team/group_report.md` (**xóa sạch mọi dấu `...`** để qua `labkit --checkpoint submit`).
3. Hoàn thiện đủ 5 slide (thêm Slide 6 nếu có demo điểm cộng CVAT) và xuất đúng tên file: **`ket-qua/present.pdf`**.

### Bước 2 (Phút 122–126): Hoàn thiện báo cáo cá nhân `report/team/2A202603090_HoTrungKien.md`
Điền đầy đủ 4 mục (**xóa hết `HoVaTen-MSSV` và mọi dấu `...`**):
- **Mục 1:** Họ tên `Hồ Trung Kiên`, MSSV `2A202603090`, Email cá nhân, Bí danh `P4 (ID 104) — Điều phối Báo cáo & Trình bày / Điểm cộng CVAT`.
- **Mục 2:** Ngưỡng/số liệu đã đối chiếu, 1 cờ đã xem (hoặc kiểm đối chứng), 1 lần đổi ý khi thấy số liệu, dấu hiệu tin nhất tách calib vs sync.
- **Mục 3:** `report/team/group_report.md`, `ket-qua/present.pdf`, `ket-qua/cvat_features.md` + `ket-qua/tinh-nang/` (nếu làm).
- **Mục 4:** Trả lời đầy đủ **3 câu Exit ticket** (5 điểm rubric!).

### Bước 3 (Phút 126–128): Commit & Push bản cuối

```powershell
git add report/team/group_report.md ket-qua/present.pdf report/team/2A202603090_HoTrungKien.md
# Nếu có làm điểm cộng Xưởng tính năng CVAT, thêm dòng sau:
# git add ket-qua/cvat_features.md ket-qua/tinh-nang
git commit -m "T5: hoan thien group_report, present.pdf va bao cao ca nhan 2A202603090"
git pull --rebase origin main
git push origin main
```

Báo ngay cho Bảo: *"Kiên đã push xong `group_report.md`, `present.pdf` và báo cáo cá nhân!"*

---

## Chặng T6 · Trình bày & Nộp LMS (Phút 135–180)

1. **Trình bày:** Điều phối chuyển slide cho Bảo (Slide 1 & 4), Khanh (Slide 2 & 3), Điệp (Slide 5), hỗ trợ trả lời chất vấn 3′ và **demo 2 phút** phần điểm cộng Xưởng tính năng CVAT (nếu có làm).
2. **Nộp LMS:** Tự đăng nhập LMS cá nhân và nộp URL fork công khai của nhóm trước hạn `GMT+7`.
