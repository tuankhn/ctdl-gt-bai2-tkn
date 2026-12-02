"""Đếm số cách chọn ô quà trong trò chơi "Mở hộp may mắn" của ví MoMo."""


from functools import lru_cache


def choose_count_v1(n, k):
    """Số cách chọn k ô khác nhau trong n ô (không kể thứ tự); k < 0 hoặc k > n thì 0.

    Ý tưởng: Quy hoạch động theo tam giác Pascal C(n, k) = C(n-1, k-1) + C(n-1, k),
    chỉ giữ một hàng (mảng 1 chiều) để tiết kiệm bộ nhớ, cập nhật từ phải sang trái.
    Độ phức tạp thời gian: O(n * k). Bộ nhớ phụ: O(k) (không dùng đệ quy, không có call stack).
    """
    if k < 0 or k > n:
        return 0
    k = min(k, n - k)  # tận dụng tính đối xứng C(n, k) = C(n, n - k)
    row = [0] * (k + 1)
    row[0] = 1
    for i in range(1, n + 1):
        gioi_han = min(i, k)
        for j in range(gioi_han, 0, -1):
            row[j] += row[j - 1]
    return row[k]


def choose_count_v2(n, k):
    """Cùng kết quả với choose_count_v1, cài theo giải pháp thứ hai.

    Ý tưởng: Dùng công thức nhân dần C(n, k) = n/1 * (n-1)/2 * ... * (n-k+1)/k,
    nhân trước rồi chia nguyên sau mỗi bước để kết quả luôn chia hết (tích k số
    nguyên liên tiếp luôn chia hết cho k!), tránh hoàn toàn số thực.
    Độ phức tạp thời gian: O(k). Bộ nhớ phụ: O(1) (không dùng đệ quy, không có call stack).
    """
    if k < 0 or k > n:
        return 0
    k = min(k, n - k)
    ket_qua = 1
    for i in range(1, k + 1):
        ket_qua = ket_qua * (n - k + i) // i
    return ket_qua


@lru_cache(maxsize=None)
def prize_message(n, k):
    """Thông báo trên màn hình trò chơi, dùng giải pháp đã chọn (choose_count_v2).

    Chọn choose_count_v2 vì có độ phức tạp thời gian O(k) tốt hơn O(n*k) của v1,
    trong khi vẫn dễ đọc, không đệ quy nên không lo tràn call stack hay chậm.
    """
    if n <= 0 or k <= 0:
        return "Dữ liệu trò chơi không hợp lệ."
    if k > n:
        return f"Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô."
    so_cach = choose_count_v2(n, k)
    return f"Có {so_cach} cách chọn {k} ô trong {n} ô."


if __name__ == "__main__":
    print(prize_message(5, 2))
    print(prize_message(10, 10))
    print(prize_message(4, 6))
    print(prize_message(0, 1))
    print(prize_message(40, 20))
    print(prize_message(60, 30))
