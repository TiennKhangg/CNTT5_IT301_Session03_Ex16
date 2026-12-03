# Phân tích và thiết kế: số cách chọn hộp quà

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `choose_count_v1(n, k)` | `n: int`, `k: int` | Số nguyên `int` là tổ hợp $C(n, k)$ số cách chọn `k` ô trong `n` ô (VD: `(5, 2)` -> `10`). | - **Bẫy 1 (`k == 0` hoặc `k == n`, với `n >= 0`)**: trả về `1`.<br>- **Bẫy 2 (`k < 0` hoặc `k > n`, hoặc `n < 0`)**: trả về `0`.<br>- **Bẫy 4 (kết quả lớn)**: dùng số nguyên lớn của Python, không qua `float`.<br>- **Bẫy 5 (bản đồ lớn)**: với `n = 40, k = 20` bị chậm rất nặng do $O(2^n)$. |
| `choose_count_v2(n, k)` | `n: int`, `k: int` | Số nguyên `int` là tổ hợp $C(n, k)$ khớp hoàn toàn với `choose_count_v1` (VD: `(5, 2)` -> `10`). | - **Bẫy 1 (`k == 0` hoặc `k == n`, với `n >= 0`)**: trả về `1`.<br>- **Bẫy 2 (`k < 0` hoặc `k > n`, hoặc `n < 0`)**: trả về `0`.<br>- **Bẫy 4 (kết quả lớn)**: chỉ dùng phép nhân và chia nguyên `//` (luôn chia hết), giữ nguyên độ chính xác 89 chữ số cho `(300, 150)`.<br>- **Bẫy 5 (bản đồ lớn)**: tính `(40, 20)` và `(300, 150)` trong vài phần nghìn giây, không `RecursionError`. |
| `prize_message(n, k)` | `n: int`, `k: int` | Chuỗi `"Có {so_cach} cách chọn {k} ô trong {n} ô."` (VD: `(5, 2)` -> `"Có 10 cách chọn 2 ô trong 5 ô."`). | - **Bẫy 1 (`k == n` với `n > 0`)**: `"Có 1 cách chọn {n} ô trong {n} ô."`; còn `k == 0` bị chặn ở Bẫy 3.<br>- **Bẫy 2 (`k > n` khi `n > 0, k > 0`)**: `"Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô."`.<br>- **Bẫy 3 (`n <= 0` hoặc `k <= 0`, kể cả `(0, 1)` hoặc kiểu không phải `int`)**: `"Dữ liệu trò chơi không hợp lệ."`.<br>- **Bẫy 4 & 5**: gọi `choose_count_v2(n, k)` nên cho kết quả chính xác tuyệt đối và hoàn thành dưới 2 giây. |

## 2. Giải pháp 1

Ý tưởng:
Sử dụng đệ quy thuần theo đồng nhất thức Pascal: để chọn `k` ô từ `n` ô, ta xét ô cuối cùng — hoặc **chọn** ô đó (còn chọn `k - 1` ô trong `n - 1` ô còn lại), hoặc **không chọn** ô đó (chọn `k` ô trong `n - 1` ô còn lại). Tổng số cách bằng $C(n - 1, k - 1) + C(n - 1, k)$.

Minh họa trên ví dụ ở mục 1:
Với `n = 5`, `k = 2`:
$C(5, 2) = C(4, 1) + C(4, 2) = (C(3, 0) + C(3, 1)) + (C(3, 1) + C(3, 2)) = (1 + 3) + (3 + 3) = 10$.

Mã giả:
```text
HÀM choose_count_v1(n, k):
    NẾU n < 0 HOẶC k < 0 HOẶC k > n:
        TRẢ VỀ 0
    NẾU k == 0 HOẶC k == n:
        TRẢ VỀ 1
    TRẢ VỀ choose_count_v1(n - 1, k - 1) + choose_count_v1(n - 1, k)
```

Ba câu hỏi kiểm tra (nếu là đệ quy); độ sâu call stack lớn nhất:
1. **Trường hợp cơ sở (Base case):** Khi `n < 0` hoặc `k < 0` hoặc `k > n` trả về `0`; khi `k == 0` hoặc `k == n` (với `n >= 0`) trả về `1`.
2. **Bước đệ quy (Recursive case):** Khi `0 < k < n`, kết hợp kết quả hai bài toán con `choose_count_v1(n - 1, k - 1) + choose_count_v1(n - 1, k)`.
3. **Tính hội tụ (Termination):** Ở mỗi nhánh gọi đệ quy, giá trị `n` luôn giảm đúng `1` đơn vị (`n - 1`), tiến dần về các miền biên (`k == 0`, `k == n`, hoặc `n < 0`) nên hàm chắc chắn dừng sau hữu hạn bước.
- **Độ sâu call stack lớn nhất:** `n` khung ngăn xếp (với `0 < k < n`, chuỗi gọi sâu nhất giảm `n` từ `n` xuống `1`), độ phức tạp ngăn xếp là $O(n)$.

## 3. Giải pháp 2

Ý tưởng:
Sử dụng công thức nhân chia nguyên lặp kết hợp tính chất đối xứng $C(n, k) = C(n, n - k)$ để giảm số bước lặp xuống `so_buoc = min(k, n - k)`. Bắt đầu từ `so_cach = 1` (ứng với $C(n, 0)$), ở mỗi bước `i` từ `1` đến `so_buoc` ta cập nhật `so_cach = so_cach * (n - i + 1) // i`; vì `so_cach` tại bước `i` chính là $C(n, i)$, tích `so_cach * (n - i + 1)` bằng $i \cdot C(n, i)$ nên luôn chia hết cho `i` và không bao giờ dùng đến số thực.

Minh họa trên ví dụ ở mục 1:
Với `n = 5`, `k = 2`:
- `so_buoc = min(2, 5 - 2) = 2`, khởi tạo `so_cach = 1`.
- Bước `i = 1`: `so_cach = 1 * (5 - 1 + 1) // 1 = 5`.
- Bước `i = 2`: `so_cach = 5 * (5 - 2 + 1) // 2 = 20 // 2 = 10`.
- Kết quả trả về: `10`.

Mã giả:
```text
HÀM choose_count_v2(n, k):
    NẾU n < 0 HOẶC k < 0 HOẶC k > n:
        TRẢ VỀ 0
    NẾU k == 0 HOẶC k == n:
        TRẢ VỀ 1
    so_buoc = min(k, n - k)
    so_cach = 1
    LẶP i TỪ 1 ĐẾN so_buoc:
        so_cach = (so_cach * (n - i + 1)) // i
    TRẢ VỀ so_cach
```

Ba câu hỏi kiểm tra (nếu là đệ quy); độ sâu call stack lớn nhất:
- Giải pháp 2 cài đặt bằng vòng lặp (không dùng đệ quy), nên không áp dụng ba câu hỏi kiểm tra đệ quy.
- **Độ sâu call stack lớn nhất:** `1` khung ngăn xếp ($O(1)$), không bao giờ gặp lỗi `RecursionError` ngay cả khi `n` rất lớn.

## 4. Đo thời gian và số lời gọi

Đo bằng `timeit` trên từng cặp `(n, k = n // 2)` (trung bình trên `5` lần chạy với GP1 và `10.000` lần chạy với GP2; bổ sung thêm `(300, 150)` cho GP2 với `1.000` lần chạy):

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số lời gọi GP1 | Số lời gọi GP2 |
|---|---|---|---|---|
| `n = 16, k = 8` | `0.001855` | `0.00000047` | `25,739` lời gọi đệ quy | `1` lời gọi hàm (`8` bước lặp) |
| `n = 18, k = 9` | `0.006557` | `0.00000054` | `97,239` lời gọi đệ quy | `1` lời gọi hàm (`9` bước lặp) |
| `n = 20, k = 10` | `0.025031` | `0.00000055` | `369,511` lời gọi đệ quy | `1` lời gọi hàm (`10` bước lặp) |
| `n = 22, k = 11` | `0.097435` | `0.00000066` | `1,410,863` lời gọi đệ quy | `1` lời gọi hàm (`11` bước lặp) |
| `n = 300, k = 150` | *(Không đo vì $O(2^n)$ treo máy)* | `0.00001500` | *(~ $2 \cdot C(300,150)$)* | `1` lời gọi hàm (`150` bước lặp) |

Phiên bản Python và máy đo:
- **Python:** `3.14.5`
- **Hệ điều hành & Kiến trúc:** `Windows 11 (Windows-11-10.0.26300-SP0) AMD64`
- **CPU:** `Intel64 Family 6 Model 186 Stepping 3, GenuineIntel (12 luồng logic)`

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | $O(2^n)$ (cụ thể $2 \cdot C(n, k) - 1$ lời gọi) | $O(\min(k, n - k))$ |
| Bộ nhớ phụ, kể cả call stack (Big-O) | $O(n)$ (do độ sâu call stack tối đa là `n`) | $O(1)$ (chỉ dùng vài biến số nguyên) |
| Kết quả đo | Tăng theo cấp số nhân: từ `0.001855s` (`n=16`) lên `0.097435s` (`n=22`), đứng yên với `n=40`. | Cực nhanh và ổn định: ~`0.5 µs` với `n=16..22`, chỉ `0.000015s` (`15 µs`) với `n=300, k=150`. |
| Dễ đọc, dễ bảo trì | Rất ngắn gọn, bám sát định nghĩa toán học của tam giác Pascal. | Ngắn gọn, rõ ràng; chỉ cần lưu ý thứ tự nhân trước chia nguyên `//` để đảm bảo chia hết. |
| Phù hợp với bối cảnh | Không đạt yêu cầu: quá chậm trên bản đồ `40` và `300` ô, không đáp ứng giới hạn 2 giây. | Rất phù hợp: chạy tức thì với `300` ô, không dùng `math`, không dùng số thực, không tốn call stack trên thiết bị Python rút gọn. |

Giải pháp được chọn và lý do:
Chọn **Giải pháp 2 (`choose_count_v2`)** cho hàm `prize_message(n, k)`. Dựa trên bảng so sánh, Giải pháp 2 đạt độ phức tạp thời gian tuyến tính $O(\min(k, n - k))$ và bộ nhớ $O(1)$, xử lý bản đồ `300` chọn `150` chỉ trong `0.000015` giây (vượt xa ngưỡng `2` giây), giữ độ chính xác tuyệt đối với số nguyên lớn 89 chữ số nhờ chia hết bằng `//`, đồng thời loại bỏ hoàn toàn nguy cơ tràn ngăn xếp (`RecursionError`) trên thiết bị chạy Python rút gọn.

## 6. Chạy tay

### Minh họa Giải pháp 1 cho `5` hộp chọn `2` — Cây lời gọi

```text
choose_count_v1(5, 2) = 10
├── choose_count_v1(4, 1) = 4
│   ├── choose_count_v1(3, 0) = 1
│   └── choose_count_v1(3, 1) = 3
│       ├── choose_count_v1(2, 0) = 1
│       └── choose_count_v1(2, 1) = 2
│           ├── choose_count_v1(1, 0) = 1
│           └── choose_count_v1(1, 1) = 1
└── choose_count_v1(4, 2) = 6
    ├── choose_count_v1(3, 1) [LẶP] = 3
    │   ├── choose_count_v1(2, 0) [LẶP] = 1
    │   └── choose_count_v1(2, 1) [LẶP] = 2
    │       ├── choose_count_v1(1, 0) [LẶP] = 1
    │       └── choose_count_v1(1, 1) [LẶP] = 1
    └── choose_count_v1(3, 2) = 3
        ├── choose_count_v1(2, 1) [LẶP] = 2
        │   ├── choose_count_v1(1, 0) [LẶP] = 1
        │   └── choose_count_v1(1, 1) [LẶP] = 1
        └── choose_count_v1(2, 2) = 1
```

### Bảng chạy tay từng bước (`n = 5, k = 2`)

| Bước | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| 1 | Gọi `C(5, 2)` tách thành `C(4, 1) + C(4, 2)`. | Kiểm tra điều kiện hợp lệ; tính `so_buoc = min(2, 3) = 2`, gán `so_cach = 1`. |
| 2 | Nhánh trái: `C(4, 1)` tách thành `C(3, 0) + C(3, 1)` -> tính `C(3, 0)=1`, `C(2, 0)=1`, `C(1, 0)=1`, `C(1, 1)=1` -> được `C(2, 1)=2`, `C(3, 1)=3`, `C(4, 1)=4`. | Vòng lặp `buoc = 1`: `so_cach = 1 * (5 - 1 + 1) // 1 = 5` (tức $C(5, 1) = 5$). |
| 3 | Nhánh phải: `C(4, 2)` tách thành `C(3, 1)` **[lặp]** + `C(3, 2)` -> tính lại toàn bộ `C(3, 1)=3`, và trong `C(3, 2)` tính lại `C(2, 1)=2` **[lặp]** + `C(2, 2)=1` -> được `C(3, 2)=3`, `C(4, 2)=6`. | Vòng lặp `buoc = 2`: `so_cach = 5 * (5 - 2 + 1) // 2 = 20 // 2 = 10` (tức $C(5, 2) = 10$). |
| 4 | Tổng hợp tại gốc: `4 + 6 = 10`. | Kết thúc vòng lặp, trả về `10`. |

Bài toán con bị tính lặp lại; tổng số lời gọi:
- **Giải pháp 1:** Có `5` bài toán con bị tính lặp lại là `C(3, 1)` (gọi 2 lần), `C(2, 0)` (gọi 2 lần), `C(2, 1)` (gọi 3 lần), `C(1, 0)` (gọi 3 lần), `C(1, 1)` (gọi 3 lần) — tổng cộng **8 lời gọi bị lặp dư thừa**; **tổng số lời gọi hàm là `19`**.
- **Giải pháp 2:** **0 bài toán con bị tính lặp lại**; **tổng số lời gọi hàm là `1`** (với đúng **`2` bước lặp** để điền trực tiếp giá trị từ $C(5, 1)$ đến $C(5, 2)$).
