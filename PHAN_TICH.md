# PHÂN TÍCH — Bài 16: Đếm số cách chọn k ô quà trong n ô (MoMo)

## 1. Phân tích Input/Output

**`choose_count_v1(n, k)` và `choose_count_v2(n, k)`**

| Đầu vào | Đầu ra |
|---|---|
| `n`, `k` là số nguyên (có thể âm, bằng 0, hoặc `k > n`) | Số nguyên `C(n, k)` (kiểu `int`, không giới hạn độ lớn) |
| `k < 0` hoặc `k > n` | trả về `0` |
| `k == 0` hoặc `k == n` (với `n >= 0`) | trả về `1` |
| trường hợp thường (`0 <= k <= n`) | trả về số tổ hợp đúng, ví dụ `(5, 2) -> 10` |

Hai hàm không kiểm tra "dữ liệu trò chơi hợp lệ" (n, k <= 0) — việc đó thuộc về `prize_message`, vì bản thân phép đếm tổ hợp vẫn có nghĩa với `n = 0`.

**`prize_message(n, k)`**

| Điều kiện | Giá trị trả về |
|---|---|
| `n <= 0` hoặc `k <= 0` | `"Dữ liệu trò chơi không hợp lệ."` |
| `0 < n < k` | `"Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô."` |
| `0 < k <= n` | `"Có {so_cach} cách chọn {k} ô trong {n} ô."` |

## 2. Hai giải pháp đề xuất

### Giải pháp 1 — Quy hoạch động theo tam giác Pascal (`choose_count_v1`)

**Ý tưởng:** Dùng công thức `C(n, k) = C(n-1, k-1) + C(n-1, k)`, xây từng hàng của tam giác Pascal từ hàng 0 đến hàng n, nhưng chỉ giữ một mảng 1 chiều kích thước `k+1` (cập nhật từ phải sang trái để không ghi đè giá trị cần dùng). Không đệ quy, không có bài toán con bị tính lại.

**Ví dụ (5 chọn 2):** mảng độ dài 3 `[1,0,0]` → sau hàng 1: `[1,1,0]` → hàng 2: `[1,2,1]` → hàng 3: `[1,3,3]` → hàng 4: `[1,4,6]` → hàng 5: `[1,5,10]` → kết quả `row[2] = 10`. ✔

**Mã giả:**
```
function choose_count_v1(n, k):
    if k < 0 or k > n: return 0
    k = min(k, n - k)
    row = array of (k+1) zeros; row[0] = 1
    for i from 1 to n:
        for j from min(i, k) down to 1:
            row[j] = row[j] + row[j-1]
    return row[k]
```

Giải pháp không dùng đệ quy nên 3 câu hỏi kiểm tra (Lesson 01) và độ sâu call stack không áp dụng (độ sâu call stack = 1, chỉ có vòng lặp).

### Giải pháp 2 — Công thức nhân dần (`choose_count_v2`)

**Ý tưởng:** Dùng `C(n,k) = ∏_{i=1..k} (n-k+i) / i`, nhân từng bước và chia nguyên ngay sau mỗi lần nhân. Vì tích của `i` số nguyên liên tiếp luôn chia hết cho `i!`, phép chia nguyên `//` tại mỗi bước không bao giờ còn dư, nên kết quả luôn chính xác tuyệt đối, không cần số thực.

**Ví dụ (5 chọn 2):** `k = min(2, 3) = 2`. i=1: `ket_qua = 1 * (5-2+1) // 1 = 4`. i=2: `ket_qua = 4 * (5-2+2) // 2 = 4*5//2 = 10`. Kết quả `10`. ✔

**Mã giả:**
```
function choose_count_v2(n, k):
    if k < 0 or k > n: return 0
    k = min(k, n - k)
    ket_qua = 1
    for i from 1 to k:
        ket_qua = ket_qua * (n - k + i) // i
    return ket_qua
```

Không đệ quy, độ sâu call stack = 1.

### (Giải pháp đệ quy ban đầu — vì sao không chọn)

Công thức `C(n,k) = C(n-1,k-1) + C(n-1,k)` nếu viết đệ quy trực tiếp (không nhớ kết quả) sẽ:
1. Có base case rõ ràng (`k==0` hoặc `k==n` → trả 1) — **có**.
2. Mỗi lời gọi đệ quy đều tiến gần hơn base case (n giảm dần) — **có**.
3. Không bị tính lặp lại bài toán con — **không**: `C(n-1, k)` và `C(n-1, k-1)` sau đó lại gọi chung nhiều `C(n-2, *)`, `C(n-3, *)`, ... → cây gọi có độ phức tạp **O(2^n)** (giống Fibonacci), với 40 chọn 20 cây có hàng tỷ lời gọi → treo máy, đúng như mô tả đề bài. Độ sâu call stack tối đa là `n` (ví dụ n=300 vẫn an toàn với stack), nhưng **thời gian** mới là vấn đề chính, không phải stack.

## 3. Đo thời gian (timeit, n = 16,18,20,22, k = n/2)

- Máy đo: Python 3.14.5 (bản chạy trong môi trường thực hiện bài này).
- Mỗi điểm đo chạy `number=2000` lần lặp bằng `timeit.timeit`, đơn vị giây cho toàn bộ 2000 lần.

| n | k | v1 (Pascal DP) — giây/2000 lần | v2 (nhân dần) — giây/2000 lần |
|---|---|---|---|
| 16 | 8  | 0.01125 | 0.00081 |
| 18 | 9  | 0.01213 | 0.00081 |
| 20 | 10 | 0.01304 | 0.00080 |
| 22 | 11 | 0.01451 | 0.00084 |

Nhận xét: v1 tăng gần tuyến tính theo `n*k` (O(n·k)); v2 gần như không đổi theo n vì chỉ phụ thuộc `k` và ở đây `k = n/2` tăng chậm, chi phí mỗi bước nhân/chia với số lớn chiếm phần nhỏ — nhanh hơn v1 khoảng 15 lần ở n=22.

Vì cả hai giải pháp đều không đệ quy nên không có số lời gọi hàm / `cache_info()` để đếm (không áp dụng `lru_cache` cho hai hàm đếm).

## 4. Bảng so sánh 5 tiêu chí

| Tiêu chí | Giải pháp 1 — Pascal DP (v1) | Giải pháp 2 — Nhân dần (v2) | Đệ quy không nhớ (ban đầu) |
|---|---|---|---|
| Thời gian (Big-O) | O(n·k) | O(k) | O(2^n) |
| Bộ nhớ phụ kể cả call stack (Big-O) | O(k) (mảng 1 chiều) | O(1) | O(n) call stack, nhưng số lời gọi O(2^n) |
| Kết quả đo (n=22,k=11) | ~0.0145s/2000 lần | ~0.00084s/2000 lần | không đo được (40 chọn 20 đã treo) |
| Dễ đọc / dễ bảo trì | Dễ hiểu, quen thuộc (Pascal), vòng lặp lồng | Ngắn gọn, 1 vòng lặp, nhưng cần hiểu vì sao chia nguyên không có dư | Ngắn nhất nhưng gây hiểu nhầm là "đã xong" khi thực ra quá chậm |
| Phù hợp bối cảnh bài (n đến 300, giới hạn 2 giây, cấm số thực) | Phù hợp, đủ nhanh | Rất phù hợp, nhanh nhất, không số thực | Không phù hợp — không đạt yêu cầu thời gian |

## 5. Lựa chọn cho `prize_message`

Chọn **Giải pháp 2 (`choose_count_v2` — công thức nhân dần)** vì:
- Thời gian O(k) tốt hơn hẳn O(n·k) của giải pháp 1, đáp ứng tốt yêu cầu 300 chọn 150 trong 2 giây (nhanh hơn ~15 lần ở số liệu đo).
- Bộ nhớ phụ O(1), không cần mảng, không đệ quy nên không có rủi ro `RecursionError`.
- Không dùng số thực, không dùng `math.comb`/`math.factorial`, đúng ràng buộc đề bài.
- Mã ngắn, một vòng lặp, dễ bảo trì.

## 6. Chạy tay với n = 5, k = 2

### Giải pháp 1 — Pascal DP (bảng giá trị được điền)

Mảng `row` kích thước `k+1 = 3`, khởi tạo `[1, 0, 0]`.

| i (hàng) | row[0] | row[1] | row[2] |
|---|---|---|---|
| khởi tạo | 1 | 0 | 0 |
| i=1 | 1 | 1 | 0 |
| i=2 | 1 | 2 | 1 |
| i=3 | 1 | 3 | 3 |
| i=4 | 1 | 4 | 6 |
| i=5 | 1 | 5 | **10** |

Không có bài toán con nào bị tính lặp lại (mỗi ô `row[j]` chỉ được cập nhật đúng một lần mỗi vòng `i`). Tổng số ô được tính (lượt cập nhật `row[j] += row[j-1]`): hàng i=1 có 1 ô, i=2 có 2 ô, i=3,4,5 có 2 ô mỗi hàng (giới hạn bởi `min(i,k)=2`) → tổng = 1+2+2+2+2 = **9 lượt cập nhật**.

### Giải pháp 2 — Nhân dần (bảng giá trị được điền)

| i | n-k+i | ket_qua trước | ket_qua sau (nhân rồi chia nguyên cho i) |
|---|---|---|---|
| 1 | 4 | 1 | 1*4 // 1 = 4 |
| 2 | 5 | 4 | 4*5 // 2 = 10 |

Kết quả cuối: **10**. Chỉ 2 vòng lặp, không có bài toán con nào cả (không chia nhỏ bài toán, tính trực tiếp theo công thức) → tổng số bước tính: **2 lượt nhân-chia**.

### (Tham khảo) Cây gọi đệ quy ban đầu C(5,2) — minh họa vì sao chậm

```
C(5,2)
├─ C(4,1)
│  ├─ C(3,0) = 1
│  └─ C(3,1)
│     ├─ C(2,0) = 1
│     └─ C(2,1)
│        ├─ C(1,0) = 1
│        └─ C(1,1) = 1
└─ C(4,2)
   ├─ C(3,1)   ← trùng với C(3,1) ở nhánh trái, bị tính lại toàn bộ cây con
   │  ├─ C(2,0) = 1
   │  └─ C(2,1)
   │     ├─ C(1,0) = 1
   │     └─ C(1,1) = 1
   └─ C(3,2)
      ├─ C(2,1)   ← lại trùng với C(2,1) đã tính ở trên
      │  ├─ C(1,0) = 1
      │  └─ C(1,1) = 1
      └─ C(2,2) = 1
```

Tổng số lời gọi ở ví dụ nhỏ này là 15, nhưng `C(3,1)` và `C(2,1)` đều bị tính lặp lại nhiều lần — với n lớn (40, 300) số lần tính lặp tăng theo cấp số mũ, đúng là nguyên nhân khiến màn hình "đứng yên".
