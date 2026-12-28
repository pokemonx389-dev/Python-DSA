# Dự đoán giá vé máy bay

Ứng dụng Streamlit chạy trên máy cá nhân. Hãy giải nén toàn bộ thư mục, gồm cả mô hình và tệp giao diện.

## Mở trên máy đã cài thư viện

Trên Windows, nhấp đúp vào `Mo_demo.cmd`. Giữ cửa sổ chạy ứng dụng mở trong lúc dùng. Nhấn Ctrl+C trong cửa sổ đó để dừng. Nếu trình duyệt chưa tự mở, dùng địa chỉ được Streamlit in ra.

Trong VS Code, có thể mở thư mục `FlightDemo` và chạy lệnh sau ở Terminal.

```powershell
python -m streamlit run app.py --server.address=127.0.0.1
```

## Cài trên máy Windows mới

Dùng Python 3.10 64 bit. Mở PowerShell tại thư mục chứa `app.py`.

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address=127.0.0.1
```

## Thử dự đoán

Đổi thông tin và nhấn **Dự đoán giá vé**. Giá ở bên phải ứng với lần gửi gần nhất. Ba mức giá ở cuối vé giữ nguyên các thông tin khác và chỉ thay số ngày đặt trước.

| Hãng bay | Hạng vé | Khởi hành | Điểm dừng | Giờ bay | Đặt trước | Giá mẫu |
|---|---|---|---|---:|---:|---:|
| Vistara | Phổ thông | Buổi sáng | Bay thẳng | 2,25 | 15 ngày | 2.592 INR |
| Air India | Thương gia | Chiều tối | 1 điểm dừng | 6,50 | 7 ngày | 55.999 INR |

Thời lượng dùng giờ thập phân. Ví dụ 2,25 nghĩa là 2 giờ 15 phút. Dữ liệu bao phủ 1–49 ngày đặt trước và 0,83–49,83 giờ bay. Trong dữ liệu gốc, chỉ Air India và Vistara có vé thương gia.

## Mô hình

Tệp `flight_grid.joblib` chứa pipeline tiền xử lý và Random Forest từ biến `best_grid_model` của notebook. Giao diện lấy hàm mũ của đầu ra để đổi log giá vé về rupee Ấn Độ (INR). R² trên tập kiểm tra là 0,960737 theo thang log giá vé.

Mô hình dùng sáu đặc trưng và không phân biệt sân bay đi hoặc đến. Giá ước tính dựa trên dữ liệu lịch sử từ [Flight Price Prediction](https://www.kaggle.com/datasets/shubhambathwal/flight-price-prediction), có thể khác giá bán hiện tại. Không cần dữ liệu CSV hoặc huấn luyện lại để chạy demo.
