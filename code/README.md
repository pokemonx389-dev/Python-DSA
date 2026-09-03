# Bài 1: Đo thời gian thực hiện của thuật toán tính giá trị đa thức

Chương trình so sánh hiệu năng giữa **Phương pháp thông thường** và **Lược đồ Horner** khi tính giá trị đa thức bậc $n$:
$$P(x) = a_0 + a_1 x + a_2 x^2 + \dots + a_n x^n$$

## 1. Cài đặt thuật toán
* **Cách 1: Phương pháp thông thường**
  * Tính từng lũy thừa $x^k$ rồi nhân với $a_k$ và cộng lại.
  * Độ phức tạp: $\mathcal{O}(n^2)$ (vòng lặp ngây thơ) hoặc $\mathcal{O}(n \log n)$ (dùng lũy thừa nhị phân `**`).
* **Cách 2: Phương pháp Horner**
  * Biến đổi: $P(x) = a_0 + x \cdot (a_1 + x \cdot (a_2 + \dots + x(a_{n-1} + a_n \cdot x)\dots))$
  * Duyệt ngược từ $a_n$ về $a_0$, mỗi bước đúng **1 phép nhân** và **1 phép cộng**.
  * Độ phức tạp: $\mathcal{O}(n)$ tối ưu.

## 2. Kết quả đo thời nghiệm ($n = 1.000, 10.000, 100.000$)
* Đo thời gian bằng `time.perf_counter()`.
* Ở mọi quy mô, Lược đồ Horner luôn cho tốc độ vượt trội và thời gian tăng tỷ lệ thuận tuyến tính $\mathcal{O}(n)$.

## 3. Cách chạy
```bash
python a.py
```
