# Nhóm 7 — Hotel Booking Demand

> **Bản thử nghiệm (v0.1)** — Đề 2, môn Lập trình Khoa học Dữ liệu.  
> Phân tích hành vi đặt phòng và các yếu tố liên quan đến việc hủy đặt phòng tại City Hotel và Resort Hotel bằng Python.

## 1. Mục tiêu
- Khám phá quy mô và mùa vụ đặt phòng.
- So sánh tỷ lệ hủy giữa hai loại khách sạn.
- Khảo sát mối liên hệ giữa thời gian đặt trước (lead time), kênh phân phối và tình trạng hủy.
- Đưa ra nhận xét dựa trên dữ liệu, không diễn giải tương quan thành quan hệ nhân quả.

## 2. Dữ liệu
Nguồn: [Hotel Booking Demand — Kaggle](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand).  
Tệp cần tải: `hotel_bookings.csv` (119.390 dòng, 32 cột trong bản dữ liệu nhóm đang dùng).

Vì giới hạn lưu trữ và bản quyền/phân phối dữ liệu, **không commit tệp CSV vào repository**. Tải dữ liệu từ nguồn trên và đặt tại `data/hotel_bookings.csv`.

## 3. Cấu trúc
```
nhom7/
├── README.md
├── requirements.txt
├── data/
│   └── .gitkeep
├── notebooks/
│   └── Hotel_Booking_Analysis.ipynb
├── src/
│   └── analysis.py
├── reports/
│   └── (báo cáo và slide sẽ bổ sung)
└── images/
    └── (biểu đồ được sinh tự động)
```

## 4. Cài đặt và chạy
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/analysis.py --input data/hotel_bookings.csv --output-dir outputs
```
Script tự tạo dữ liệu đã xử lý, bảng CSV tổng hợp và biểu đồ trong thư mục `outputs/`.

## 5. Câu hỏi phân tích dự kiến
1. Có bao nhiêu lượt đặt phòng ở từng loại khách sạn?
2. Tỷ lệ hủy đặt phòng toàn bộ dữ liệu là bao nhiêu?
3. City Hotel và Resort Hotel khác nhau thế nào về tỷ lệ hủy?
4. Tháng nào có số lượt đặt phòng cao nhất?
5. Mùa nào có nhu cầu đặt phòng cao nhất?
6. Thời gian đặt trước liên quan thế nào đến tỷ lệ hủy?
7. Số đêm lưu trú phổ biến là bao nhiêu?
8. Kênh phân phối nào có tỷ lệ hủy cao?
9. Nhóm khách đi cùng trẻ em có đặc điểm đặt phòng ra sao?
10. Khách quay lại và khách mới có tỷ lệ hủy khác nhau không?

## 6. Kết quả sơ bộ từ tệp CSV nhóm cung cấp
Các con số dưới đây được tính trực tiếp trên tệp CSV đầu vào trước khi loại các dòng trùng:
- Tổng số quan sát: **119.390**; số cột: **32**.
- Tỷ lệ hủy chung: **37,04%**.
- City Hotel: **79.330** lượt; tỷ lệ hủy **41,73%**.
- Resort Hotel: **40.060** lượt; tỷ lệ hủy **27,76%**.
- Tháng có nhiều lượt đặt nhất: **August (13.877)**.
- Dữ liệu có **31.994 dòng trùng hoàn toàn**; cần ghi nhận và đánh giá trước khi quyết định loại trùng để tránh làm sai lệch số liệu.
- Giá trị thiếu: children **4**, country **488**, agent **16.340**, company **112.593**. Không nên xóa toàn bộ dòng có thiếu; cần xử lý theo ý nghĩa từng cột.

Đây là kết quả mô tả, chưa chứng minh nguyên nhân gây hủy.

## 7. Phân công nhóm (3 thành viên)
| Thành viên | Phần việc |
|---|---|
| Thành viên 1 | Kiểm tra, làm sạch dữ liệu, tạo biến mới |
| Thành viên 2 | Phân tích bằng Pandas, trả lời 10 câu hỏi |
| Thành viên 3 | Biểu đồ, báo cáo, slide và tổng hợp phát hiện |

Điền tên thật và cập nhật đóng góp sau khi nhóm thống nhất.

## 8. Tiến độ
- [x] Tạo khung repository và hướng dẫn chạy.
- [x] Thêm script phân tích thử và biểu đồ.
- [x] Thêm notebook thử nghiệm: `notebooks/Hotel_Booking_Analysis.ipynb`.
- [ ] Hoàn thiện báo cáo 5–8 trang và slide.
- [ ] Bổ sung tên thành viên, nhật ký đóng góp và kết luận cuối cùng.

## 9. Giới hạn
Kết quả phụ thuộc vào cách xử lý dòng trùng, giá trị thiếu và dữ liệu ngoại lệ. Các so sánh trong dự án mang tính mô tả/khám phá; không thể kết luận quan hệ nhân quả chỉ từ các biểu đồ và thống kê nhóm.
