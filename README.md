# Nhận diện nhân vật Doraemon bằng KNN

Ứng dụng Machine Learning hoàn chỉnh: đọc ảnh đã gán nhãn, biến ảnh thành đặc trưng số, huấn luyện và chọn cấu hình KNN tốt nhất, đánh giá mô hình, lưu mô hình, và chạy một trang web để tải ảnh lên. Trang web dự đoán nhân vật và hiển thị 5 ảnh giống nhất làm căn cứ.

## Nội dung

| File | Mô tả |
| --- | --- |
| `xu_ly_anh.py` | Các hàm dùng chung: đọc ảnh, liệt kê ảnh và nhãn, hai cách tạo đặc trưng (điểm ảnh, màu sắc) |
| `kham_pha_du_lieu.py` | Đếm số ảnh mỗi nhân vật, kiểm tra kích thước và ảnh lỗi, xem thử ảnh |
| `huan_luyen.py` | Tạo đặc trưng, chia dữ liệu, chọn cấu hình bằng GridSearchCV, đánh giá trên tập kiểm tra, lưu mô hình |
| `app.py` | Trang web Flask: tải ảnh lên, dự đoán, hiển thị các ảnh giống nhất |
| `kiem_tra_xu_ly_anh.py` | Kiểm tra các hàm trong `xu_ly_anh.py` |
| `kiem_tra_mo_hinh.py` | Kiểm tra tệp mô hình đã lưu |
| `requirements.txt` | Các thư viện cần cài |

## Chuẩn bị dữ liệu

Ảnh **không** có trong kho mã. Tạo thư mục `du_lieu/` cạnh các tệp code, mỗi nhân vật một thư mục con; **tên thư mục con chính là nhãn**:

```text
du_lieu/
├── Doraemon/
├── Jaian/
├── Nobita/
├── Shizuka/
└── Suneo/
```

## Cài đặt

Tạo môi trường ảo và cài thư viện (đã kiểm tra với Python 3.13):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Trên Windows, dùng `python` thay cho `python3` và kích hoạt môi trường bằng `.venv\Scripts\activate`.

## Chạy

Chạy lần lượt từ thư mục dự án:

```bash
python kham_pha_du_lieu.py
python huan_luyen.py
python app.py
```

- `kham_pha_du_lieu.py` và `huan_luyen.py` mở cửa sổ hình; đóng cửa sổ để chương trình chạy tiếp.
- `huan_luyen.py` tạo tệp `mo_hinh/knn_doraemon.joblib`; `app.py` cần tệp này để khởi động.
- Mỗi lần thay đổi ảnh trong `du_lieu/`, chạy lại `huan_luyen.py` rồi khởi động lại `app.py`.

## Kết quả với bộ ảnh đã thử (250 ảnh, 50 ảnh mỗi nhân vật)

| Nội dung | Kết quả |
| --- | --- |
| Cách tạo đặc trưng được chọn | Màu sắc (64 tỷ lệ màu) |
| Cấu hình tốt nhất | k = 7, `weights="distance"` |
| Độ chính xác cross-validation | 0.585 (đặc trưng điểm ảnh: 0.565) |
| Độ chính xác trên tập kiểm tra | 0.48 (đúng 24/50 ảnh; đoán ngẫu nhiên: 0.20) |
| Nhân vật dễ nhận diện nhất | Doraemon (F1 0.71) |
| Hạn chế chính | Màu nền chiếm phần lớn đặc trưng màu sắc; mô hình luôn chọn một trong 5 nhân vật, kể cả với ảnh không phải nhân vật nào |

Kết quả phụ thuộc vào bộ ảnh: ảnh cắt sát nhân vật, nền đơn giản và nhiều ảnh hơn cho mỗi nhân vật sẽ cho độ chính xác cao hơn.
