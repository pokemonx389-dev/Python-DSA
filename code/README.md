# Cấu Trúc Dữ Liệu & Giải Thuật (DSA) - Bài Tập Về Nhà

Kho lưu trữ mã nguồn và lời giải chi tiết cho các bài tập thực hành môn Phân tích Thiết kế Giải thuật & Cấu trúc Dữ liệu.

* **Tác giả:** [pokemonx389-dev](https://github.com/pokemonx389-dev)
* **Ngôn ngữ:** Python 3.x
* **Repository:** [https://github.com/pokemonx389-dev/Python-DSA](https://github.com/pokemonx389-dev/Python-DSA)

---

## 📁 Cấu Trúc Thư Mục

```text
Python-DSA/
├── code/
│   ├── a.py                                                    # Bài 1: Tính đa thức & Lược đồ Horner
│   ├── bai_2.py                                                # Bài 2: Phân tích độ phức tạp thuật toán
│   ├── BÀI TẬP VỀ NHÀ _ Bài 1.docx.pdf                         # Đề bài tập 1
│   ├── BÀI TẬP VỀ NHÀ _ Phân tích độ phức tạp thuật toán.pdf   # Đề bài tập 2
│   └── README.md                                               
└── README.md                                                   # Tài liệu tổng hợp & Lời giải
```

---

## 📌 Bài 1: Đo Thời Gian Thực Hiện Của Thuật Toán Tính Đa Thức

**File mã nguồn:** [`code/a.py`](code/a.py)

Tính giá trị đa thức bậc $n$:
$$P(x) = a_0 + a_1 x + a_2 x^2 + \dots + a_n x^n$$

### 1. Hai phương pháp cài đặt:
1. **Phương pháp thông thường (Cách 1):** Tính từng lũy thừa $x^k$ riêng biệt rồi nhân với $a_k$ và cộng lại.
   * Độ phức tạp: $\mathcal{O}(n^2)$ (vòng lặp ngây thơ $\dfrac{n(n+1)}{2}$ phép nhân) hoặc $\mathcal{O}(n \log n)$ (dùng hàm mũ tối ưu).
2. **Phương pháp Horner (Cách 2):** Nhóm nhân tử lồng nhau:
   $$P(x) = a_0 + x \cdot (a_1 + x \cdot (a_2 + \dots + x(a_{n-1} + a_n \cdot x)\dots))$$
   * Duyệt ngược từ $a_n$ về $a_0$, mỗi bước đúng **1 phép nhân** và **1 phép cộng**.
   * Độ phức tạp tối ưu: $\mathcal{O}(n)$ (đúng $n$ phép nhân và $n$ phép cộng).

### 2. Bảng kết quả thực nghiệm mẫu:
| $n$ | Thời gian (Cách 1) | Thời gian (Cách 2 - Horner) | Nhận xét |
| :--- | :--- | :--- | :--- |
| **1.000** | $\approx 0.000150\text{ s}$ | $\approx 0.000095\text{ s}$ | Horner nhanh hơn $\approx 1.5 - 1.6$ lần |
| **10.000** | $\approx 0.001550\text{ s}$ | $\approx 0.000980\text{ s}$ | Horner nhanh hơn $\approx 1.5 - 1.6$ lần |
| **100.000** | $\approx 0.014200\text{ s}$ | $\approx 0.009500\text{ s}$ | Horner nhanh hơn $\approx 1.5$ lần |

*(Nếu so sánh với vòng lặp ngây thơ $\mathcal{O}(n^2)$, Horner chạy nhanh hơn từ **hàng trăm đến hàng nghìn lần**)*.

### 3. Trả lời câu hỏi thảo luận:
1. **Vì sao Horner nhanh hơn rõ rệt?** Tận dụng trực tiếp kết quả tích lũy của bước trước, loại bỏ hoàn toàn các phép tính lũy thừa trùng lặp và chi phí gọi hàm.
2. **Số phép cộng và nhân:** 
   * Cách 1 (ngây thơ): $n$ phép cộng, $\dfrac{n(n+1)}{2}$ phép nhân.
   * Cách 2 (Horner): đúng $n$ phép cộng và đúng $n$ phép nhân.
3. **Kết quả thực nghiệm có khớp lý thuyết không?** Hoàn toàn khớp, thời gian chạy của Horner tăng tỷ lệ thuận tuyến tính $\mathcal{O}(n)$.

---

## 📌 Bài 2: Phân Tích Độ Phức Tạp Thuật Toán

**File mã nguồn:** [`code/bai_2.py`](code/bai_2.py)

### Phần 1: Lý thuyết ký hiệu tiệm cận
1. **Câu 1:** Nếu $f(n) = \Theta(g(n))$ thì khẳng định nào luôn đúng?
   * 👉 **Đáp án: C. Cả A và B đúng** (vừa là $\mathcal{O}(g(n))$ vừa là $\Omega(g(n))$).
2. **Câu 2:** Nếu $f(n) = \mathcal{O}(g(n))$ và $g(n) = \mathcal{O}(f(n))$:
   * 👉 **Kết luận:** $f(n) = \Theta(g(n))$ (hai hàm có cùng bậc tăng trưởng tiệm cận).
3. **Câu 3:** Với $f(n) = 3n^2 + 10n$ và $g(n) = n^2$:
   * $\lim_{n \to \infty} \dfrac{3n^2 + 10n}{n^2} = 3 \implies 0 < 3 < \infty$.
   * 👉 **Kết luận chính xác nhất:** $f(n) = \Theta(n^2)$.

### Phần 2: Phân tích đoạn mã giả `Example(A[1..n])`
```text
Algorithm Example(A[1..n])
    sum <- 0
    for i <- 1 to n do
        for j <- 1 to i do
            sum <- sum + A[j]
        end for
    end for
    return sum
```
* **Số phép cộng:** $N_{\text{cộng}} = \sum_{i=1}^n i = \dfrac{n(n + 1)}{2} = \dfrac{n^2 + n}{2}$
* **Số phép gán cho `sum`:** $N_{\text{gán}} = 1 + \dfrac{n(n + 1)}{2} = 1 + \dfrac{n^2 + n}{2}$
* **Tổng số phép toán cốt lõi:** $T(n) = n^2 + n + 1$
* **Độ phức tạp tiệm cận:**
  * Chặn trên: $T(n) = \mathcal{O}(n^2)$
  * Chặn dưới: $T(n) = \Omega(n^2)$
  * Chặn chặt: $T(n) = \Theta(n^2)$

### Kiểm chứng thực nghiệm (tự động chạy trong `bai_2.py`):
| $n$ | Số phép cộng thực tế | Số phép gán `sum` | Công thức $\dfrac{n(n+1)}{2}$ | Kết quả |
| :--- | :--- | :--- | :--- | :--- |
| **1** | 1 | 2 | 1 | Khớp 100% |
| **5** | 15 | 16 | 15 | Khớp 100% |
| **10** | 55 | 56 | 55 | Khớp 100% |
| **100** | 5.050 | 5.051 | 5.050 | Khớp 100% |
| **500** | 125.250 | 125.251 | 125.250 | Khớp 100% |

---

## 🚀 Hướng Dẫn Chạy Chương Trình

Mở Terminal trong thư mục dự án:

```powershell
# Chạy Bài 1: Đo thời gian đa thức & Lược đồ Horner
python code/a.py

# Chạy Bài 2: Kiểm chứng phân tích độ phức tạp thuật toán
python code/bai_2.py
```
