# Hướng dẫn Phân công & Điều phối Nhóm N04 (4 thành viên) · Day 27 (Fusion Audit)

Tài liệu này tổng hợp phân công công việc cho **4 thành viên**, quy ước đặt tên, bản đồ phụ thuộc (**Song song vs Đợi nhau**), quyền sở hữu tệp (tránh xung đột Git) và đường dẫn tới guideline chi tiết cho từng người.

---

## 1. Thông tin chung & Quy ước hằng số

| Tham số | Giá trị cố định của nhóm | Ghi chú |
| --- | --- | --- |
| **Mã nhóm (`--group`)** | `N04` | Dùng khi tạo task CVAT (`D27-N04-seq0N`) |
| **SEED** | `004` | Dùng nếu có script/thử nghiệm ngẫu nhiên (nhánh B/C hoặc phép thử ngược) |
| **Nhánh mục tiêu** | Nhánh `A` + điểm cộng Xưởng tính năng CVAT | Kiên (`104`) có thể làm song song điểm cộng trên `seq01..04` |
| **CVAT local** | `http://localhost:8080` (bản `≥ 2.84.0`) | Mỗi người chạy local trên máy riêng, không chia sẻ mật khẩu |
| **Ngân sách mở ảnh** | Tối đa **30 lượt** cả nhóm | ≤ 3 lượt/track, ≤ 10 lượt/sequence. Chỉ **Khanh (`P2`)** ghi `audit_log.csv` |
| **Mốc cứng 1** | **Phút 80** — Tag `lock-d27` | Bắt buộc push tag trước khi chạy `sequence_05` |
| **Mốc cứng 2** | **Phút 135** — `labkit --checkpoint submit` | Đủ hồ sơ `ket-qua/` + `report/team/` (đủ 4 MSSV, qua `labkit` 0 lỗi) |

### Bảng thành viên & định danh

| ID nội bộ | Bí danh (`reviewer`) | Họ tên | GitHub | MSSV | Vai trò chính | Guideline chi tiết |
| :---: | :---: | --- | --- | --- | --- | --- |
| **`101`** | **`P1`** | **Nguyễn Văn Bảo** *(Lead)* | `@baobao201` | `2A202603104` | Lead · Trưởng guideline · Người chạy lệnh & Git | [101_NguyenVanBao_Lead.md](101_NguyenVanBao_Lead.md) |
| **`102`** | **`P2`** | **Vũ Duy Khanh** | `@o0DzeroK0o` | `2A202603142` | Trưởng nhật ký (`audit_log.csv`) · Báo cáo bộ kiểm tra (`check_report.md`) | [102_VuDuyKhanh.md](102_VuDuyKhanh.md) |
| **`103`** | **`P3`** | **Nguyễn Tuấn Điệp** | `@diepnguyentuan` | `2A202603057` | Trưởng QC (`qc6.csv`, `decision.md`) | [103_NguyenTuanDiep.md](103_NguyenTuanDiep.md) |
| **`104`** | **`P4`** | **Hồ Trung Kiên** | `@TrungKien0905` | `2A202603090` | Điều phối Báo cáo & Trình bày (`group_report.md`, `present.pdf`) · Điểm cộng CVAT | [104_HoTrungKien.md](104_HoTrungKien.md) |

---

## 2. Phân chia máy CVAT & Quyền sở hữu tệp (Zero Conflict)

> **Nguyên tắc vàng:** Mỗi tệp trong `ket-qua/` và `report/team/` chỉ có **1 người duy nhất được quyền sửa & commit** để tuyệt đối không xảy ra merge conflict.

| Thành viên | Sequence CVAT trên máy riêng | Tên Task CVAT | Tệp sở hữu ghi (độc quyền commit) |
| --- | --- | --- | --- |
| **Bảo (`101` / `P1`)** | `sequence_01` (T1, T3)<br>`sequence_05` (T4 hold-out) | `D27-N04-seq01`<br>`D27-N04-seq05` | `TEAM.md`<br>`ket-qua/track_health_01..04.csv`<br>`ket-qua/thresholds.yaml`<br>`ket-qua/flags_01..04.csv`<br>`ket-qua/flags_holdout.csv`<br>`report/team/2A202603104_NguyenVanBao.md` |
| **Khanh (`102` / `P2`)** | `sequence_02` (T3)<br>`sequence_04` (T3) | `D27-N04-seq02`<br>`D27-N04-seq04` | `ket-qua/audit_log.csv` *(duy nhất)*<br>`ket-qua/check_report.md`<br>`report/team/2A202603142_VuDuyKhanh.md` |
| **Điệp (`103` / `P3`)** | `sequence_03` (T3) | `D27-N04-seq03` | `ket-qua/qc6.csv`<br>`ket-qua/decision.md`<br>`report/team/2A202603057_NguyenTuanDiep.md` |
| **Kiên (`104` / `P4`)** | Hỗ trợ soi `sequence_05` (T4 hold-out sau `lock-d27`) | `D27-N04-seq05` *(nếu soi trên máy Kiên)* | `report/team/group_report.md`<br>`ket-qua/present.pdf`<br>`report/team/2A202603090_HoTrungKien.md`<br>*(điểm cộng)* `ket-qua/cvat_features.md`, `ket-qua/tinh-nang/` |

---

## 3. Bản đồ Song song vs Phụ thuộc (Đợi nhau) theo 6 chặng

```mermaid
flowchart TD
    S0["Trước buổi: Bảo mời collaborator -> Cả 4 SONG SONG cài Python & nâng CVAT >= 2.84"]
    S0 --> T1A["T1 (0-15'): SONG SONG giải nén data/ & dựng CVAT<br/>Bảo: seq01 | Khanh: seq02,04 | Điệp: seq03 | Kiên: clone & kiểm môi trường"]
    T1A --> T2["T2 (15-40'): Bảo sinh track_health_01..04.csv & chốt thresholds.yaml"]
    T2 --> T3A["T3 (40-42'): Bảo chạy fusion_checks_l2.py sinh flags_01..04.csv & push"]
    T3A --> T3B["T3 (42-75'): SONG SONG 4 NGƯỜI<br/>Bảo: soi seq01 & điền checked/correct<br/>Khanh: soi seq02/04, ghi audit_log & check_report<br/>Điệp: soi seq03 & nháp qc6/decision<br/>Kiên: dựng khung group_report, khung 5 slide & làm điểm cộng cvat_features (seq01..04)"]
    T3B --> T3C["T3 (75-80'): ĐỢI Khanh push audit_log & check_report<br/>Bảo pull -> labkit --checkpoint flags -> TAG lock-d27 & PUSH"]
    T3C --> T4A["T4 (80-95'): ĐỢI tag lock-d27 & zip seq05<br/>Bảo chạy seq05 ĐÚNG 1 LẦN -> flags_holdout.csv<br/>Kiên hỗ trợ soi seq05 | Điệp tạo khung qc6 & decision (seq01..04) | Khanh cập nhật audit_log"]
    T4A --> T5A["T5 (95-128'): SONG SONG sau khi có flags_holdout.csv<br/>Điệp: chốt qc6.csv, decision.md + gửi Slide 5 cho Kiên + báo cáo 103<br/>Khanh: chốt audit_log, check_report + gửi Slide 2-3 cho Kiên + báo cáo 102<br/>Bảo: gửi Slide 1,4 cho Kiên + báo cáo 101<br/>Kiên: chốt group_report.md, present.pdf, cvat_features.md + báo cáo 104"]
    T5A --> T5B["T5 (128-135'): ĐỢI Khanh, Điệp & Kiên push -> Bảo pull -> labkit --checkpoint submit -> PUSH"]
    T5B --> T6["T6 (135-180'): Cả 4 SONG SONG nộp link fork lên LMS + Trình bày 6' (Bảo S1,4 | Khanh S2,3 | Điệp S5 | Kiên Q&A & demo 2' điểm cộng)"]
```

### Tóm tắt nhanh các điểm ĐỢI NHAU quan trọng (Critical Handoffs)

| Thời điểm | Ai phải đợi ai? | Đợi điều gì? | Trong lúc đợi làm gì cho khỏi trống? |
| --- | --- | --- | --- |
| **T3 (phút 42–75)** | Cả nhóm phối hợp Khanh (`102`) | Khanh cấp lượt trong quỹ 30 lượt & ghi `audit_log.csv` | Soi song song (`Bảo:01`, `Khanh:02/04`, `Điệp:03`); Kiên dựng khung `group_report.md`, khung 5 slide & code điểm cộng `cvat_features` trên `seq01..04` |
| **T3 (phút 75)** | Bảo (`101`) đợi Khanh (`102`) & Điệp (`103`) | Điệp báo kết quả soi `seq03`; Khanh push `audit_log.csv` + `check_report.md` | Bảo cập nhật `checked/correct` cho `flags_01..04.csv` |
| **T4 (phút 80–85)** | Khanh, Điệp & Kiên đợi Bảo (`101`) | Bảo push tag `lock-d27` và chạy `flags_holdout.csv` | Điệp tạo `qc6.csv` & `decision.md` cho `seq01..04`; Kiên hoàn thiện Slide 1–3 & điểm cộng |
| **T5 (phút 112)** | Kiên (`104`) đợi Bảo, Khanh & Điệp | Số liệu chốt: Slide 1 & 4 (Bảo), Slide 2 & 3 (Khanh), Slide 5 & quyết định (Điệp) | Kiên hoàn thiện trước phần chung `group_report.md`, báo cáo cá nhân `2A202603090_HoTrungKien.md` và `cvat_features.md` |
| **T5 (phút 128)** | Bảo (`101`) đợi Khanh, Điệp & Kiên | Push toàn bộ tệp sở hữu + đủ 4 báo cáo cá nhân để chạy `--checkpoint submit` | Bảo hoàn thiện `2A202603104_NguyenVanBao.md` |

---

## 4. Lưu ý kỹ thuật quan trọng

1. **Nhóm đủ 4 thành viên (`labkit --checkpoint` đạt 0 lỗi):**
   - `TEAM.md` đã có đủ 4 MSSV hợp lệ (`2A202603104`, `2A202603142`, `2A202603057`, `2A202603090`) → mọi lệnh `python -m labkit --checkpoint <mốc>` phải trả về mã thoát `0` (không lỗi).
2. **Tên repo trên GitHub:**
   - Coach đã xác nhận giữ nguyên tên repo `K5-L23-Day27-NguyenVanBao-2A20260310-Fusion-Audit-Student` (để chế độ **public**).
3. **Không commit dữ liệu cấm:**
   - Tuyệt đối không commit thư mục `data/`, zip task CVAT (lưu ngoài repo tại `../d27-cvat/`), ảnh `.jpg/.png`, file `.pcd/.bin`, mật khẩu CVAT hay `.env`.
4. **Quy tắc Git:**
   - Luôn chạy `git pull --rebase origin main` trước khi `git push origin main` và chỉ sửa các tệp thuộc quyền sở hữu của mình.
5. **Nộp LMS:**
   - **Cả 4 thành viên đều phải tự nộp URL fork công khai lên LMS** bằng tài khoản cá nhân trước hạn `GMT+7`.
