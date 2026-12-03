"""Đếm số cách chọn ô quà trong trò chơi "Mở hộp may mắn" của ví MoMo."""


from functools import lru_cache


def choose_count_v1(n, k):
    """Số cách chọn k ô khác nhau trong n ô (không kể thứ tự); k < 0 hoặc k > n thì 0.

    Ý tưởng (Giải pháp 1 - Đệ quy thuần theo công thức Pascal):
    Xét ô cuối cùng: hoặc chọn ô này (cần chọn k - 1 ô trong n - 1 ô còn lại),
    hoặc không chọn ô này (chọn k ô trong n - 1 ô còn lại).
    Độ phức tạp: Thời gian O(2^n), Bộ nhớ phụ (call stack) O(n).
    """
    if n < 0 or k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    return choose_count_v1(n - 1, k - 1) + choose_count_v1(n - 1, k)


def choose_count_v2(n, k):
    """Cùng kết quả với choose_count_v1, cài theo giải pháp thứ hai.

    Ý tưởng (Giải pháp 2 - Vòng lặp nhân chia nguyên kết hợp đối xứng):
    Tận dụng tính đối xứng C(n, k) = C(n, n - k) để giảm k xuống min(k, n - k),
    sau đó tính lần lượt C(n, i) = C(n, i - 1) * (n - i + 1) // i với i từ 1 đến k.
    Phép chia nguyên (//) luôn chia hết vì tích trước chia là bội của i, tránh hoàn toàn số thực.
    Độ phức tạp: Thời gian O(min(k, n - k)), Bộ nhớ phụ O(1).
    """
    if n < 0 or k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1

    so_buoc = min(k, n - k)
    so_cach = 1
    for buoc in range(1, so_buoc + 1):
        so_cach = so_cach * (n - buoc + 1) // buoc
    return so_cach


@lru_cache(maxsize=None)
def prize_message(n, k):
    """Thông báo trên màn hình trò chơi, dùng giải pháp đã chọn (choose_count_v2).

    Ý tưởng:
    Kiểm tra dữ liệu hợp lệ (n > 0, k > 0), kiểm tra đủ ô (k <= n),
    rồi gọi choose_count_v2(n, k) để tính nhanh số cách chọn không bị giới hạn độ sâu đệ quy.
    Độ phức tạp: Thời gian O(min(k, n - k)), Bộ nhớ phụ O(1) mỗi lần tính mới.
    """
    if (
        not isinstance(n, int)
        or not isinstance(k, int)
        or isinstance(n, bool)
        or isinstance(k, bool)
        or n <= 0
        or k <= 0
    ):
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
