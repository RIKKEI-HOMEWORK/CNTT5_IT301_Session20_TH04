# Phân tích và thiết kế: cước taxi Vinasun

## 1. Input / Output

Chương trình bắt đầu với xe 4 chỗ. Dữ liệu từ bàn phím có kiểu `str`. Sau khi kiểm tra, quãng đường được lưu bằng số nguyên theo đơn vị 0,1 km và tiền cước được tính bằng đồng.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bảng cước | Chọn `"1"` | In ngưỡng và đơn giá của từng bậc theo loại xe đang chọn. Xe 4 chỗ có các đơn giá 12.000, 15.800, 13.600 và 11.000 đồng/km. | Sau khi đổi sang xe 7 chỗ, bảng dùng các đơn giá 13.000, 17.600, 15.000 và 12.400 đồng/km. |
| 2. Chọn loại xe | Chọn `"2"` rồi nhập `"4"` hoặc `"7"` | Ví dụ `Đang tính cho xe 7 chỗ`. Lựa chọn được giữ cho các chuyến sau. | Nhập sai thì in `Lỗi: Loại xe phải là 4 hoặc 7` và giữ loại xe cũ. |
| 3. Tính một chuyến | Chọn `"3"` rồi nhập một quãng đường, ví dụ `"12.5"` | Xe 4 chỗ đi 12.5 km thuộc bậc 3, cước 188.200đ. Đúng 10 km vẫn thuộc bậc 2. | Với `0`, `1000`, `12.55`, `1,5`, `5.`, `.5` hoặc chữ, in `Lỗi: Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân`. |
| 4. Tính nhiều chuyến | Chọn `"4"` rồi nhập một chuỗi như `"12.5; 0.8; 31"` | In từng chuyến theo thứ tự nhập. Với xe 4 chỗ, dòng cuối là `Tổng 3 chuyến: 635.000đ`. Với xe 7 chỗ, tổng là 703.100đ. | Nếu tất cả các phần đều trống, in `Lỗi: Chưa nhập chuyến nào`. Nếu có chuyến sai, chỉ báo lỗi kèm số thứ tự chuyến đó. |
| 5. Thoát | Chọn `"5"` | In `Tạm biệt!` rồi kết thúc chương trình. | Lựa chọn sai ở menu chính in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi cho nhập lại. |

Ví dụ nhập `3; 0; 5` ở chức năng 4. Chương trình chỉ báo dòng sau trước khi quay về menu.

```text
Lỗi: Chuyến thứ 2: Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân
```

Các phần rỗng được bỏ qua. Ví dụ `12.5; 0.8 ;; 31` có ba chuyến. Hàm `many_trips` trả về danh sách các bộ `(quãng đường theo 0,1 km, chỉ số bậc, cước)`. Với xe 4 chỗ, kết quả là `[(125, 2, 188200), (8, 0, 9600), (310, 3, 437200)]`.

## 2. Luồng chương trình và menu phụ

1. Gán `car = "4"` một lần trước vòng lặp chính.
2. Gọi `show_menu(car)` và đọc lựa chọn. Bỏ khoảng trắng ở hai đầu chuỗi nhập.
3. Chọn 1 thì gọi `show_table(car)` để in bảng cước của xe đang chọn.
4. Chọn 2 thì hiện menu phụ gồm xe 4 và 7 chỗ. Gọi `check_car` để kiểm tra loại xe. Chỉ khi hàm trả về mã hợp lệ mới gán mã đó cho `car` và in thông báo xác nhận.
5. Chọn 3 thì dùng `parse_km` đổi quãng đường sang số nguyên. Gọi `tier_of` để tra bậc và `fare` để tính cước. Dùng `show_km` và `money` để định dạng dòng kết quả.
6. Chọn 4 thì gọi `many_trips`. Hàm tách chuỗi theo dấu chấm phẩy, bỏ phần trống rồi kiểm tra từng chuyến. Khi gặp lỗi, số thứ tự chuyến sai bằng số chuyến hợp lệ đã lưu cộng 1. Chỉ sau khi hàm trả về thành công, menu mới in các chuyến và cộng tổng tiền.
7. Chọn 5 thì thoát vòng lặp và in lời chào. Lựa chọn khác được báo là không hợp lệ.
8. Nếu một thao tác phát sinh `ValueError`, `main` in tiền tố `Lỗi: ` kèm thông báo rồi quay về bước 2. Các thao tác hợp lệ chưa thoát cũng quay về bước 2.

Các hàm trong `cuoc_taxi.py` chỉ xử lý dữ liệu, trả kết quả hoặc báo lỗi. Việc nhập và in được thực hiện ở `main.py`.

## 3. bisect_left hay bisect_right: bảng bậc

Chọn **`bisect_left(LIMITS, tenths)`** với `LIMITS = [10, 100, 300]`. Kết quả bằng số ngưỡng nhỏ hơn hẳn quãng đường. Nếu quãng đường đúng bằng một ngưỡng thì ngưỡng đó chưa bị vượt qua, nên chuyến vẫn thuộc bậc dưới.

Trong Python, chỉ số bậc bắt đầu từ 0. Khi in ra, cộng thêm 1 để tài xế nhìn thấy các bậc từ 1 đến 4.

| Quãng đường | Giá trị lưu | `bisect_left` | Bậc khi dùng trái | `bisect_right` | Bậc khi dùng phải |
|---|---|---|---|---|---|
| 1.0 km | 10 | 0 | **1** | 1 | 2 |
| 1.1 km | 11 | 1 | **2** | 1 | 2 |
| 10.0 km | 100 | 1 | **2** | 2 | 3 |
| 10.1 km | 101 | 2 | **3** | 2 | 3 |
| 30.0 km | 300 | 2 | **3** | 3 | 4 |
| 30.1 km | 301 | 3 | **4** | 3 | 4 |

Ví dụ, với 10 km, giá trị lưu là 100. Chỉ có ngưỡng 10 nhỏ hơn 100 nên `bisect_left` trả 1, tương ứng bậc 2. `bisect_right` tính luôn ngưỡng 100 nên trả 2, làm màn hình hiện bậc 3 quá sớm. Hai cách khác nhau ở đúng ba ngưỡng 1, 10 và 30 km.

## 4. Cước lũy tiến: giải thuật, chạy tay 12.5 km

### Các bước tính cước

1. Kiểm tra mã xe, lấy danh sách đơn giá `rates = RATES[car]`. Đổi quãng đường hợp lệ sang số nguyên `tenths`.
2. Tìm chỉ số bậc cuối `last = tier_of(tenths)`. Khởi tạo `start = 0` và `total = 0`.
3. Với mỗi bậc `i` từ 0 đến trước `last`, lấy `end = LIMITS[i]`. Quãng đường đi hết trong bậc này là `end - start` đơn vị. Cộng `(end - start) * rates[i] // 10` vào `total` rồi đặt `start = end`.
4. Phần còn lại ở bậc cuối là `tenths - start` đơn vị. Cộng `(tenths - start) * rates[last] // 10` rồi trả tổng tiền.
5. Khi hiển thị, cộng 1 vào chỉ số bậc, định dạng quãng đường với một chữ số thập phân và tiền với dấu chấm phân cách hàng nghìn.

### Chạy tay xe 4 chỗ đi 12.5 km

`parse_km("12.5")` trả `125`. Hai ngưỡng 10 và 100 đã được vượt qua nên `last = 2`, tức bậc 3.

| Bậc | Phần đường tính tiền | Đơn vị 0,1 km | Đơn giá mỗi km | Tiền bậc này | Cộng dồn |
|---|---|---|---|---|---|
| 1 | Từ 0 đến 1 km | 10 − 0 = 10 | 12.000đ | 12.000đ | 12.000đ |
| 2 | Trên 1 đến 10 km | 100 − 10 = 90 | 15.800đ | 142.200đ | 154.200đ |
| 3 | Trên 10 đến 12.5 km | 125 − 100 = 25 | 13.600đ | 34.000đ | **188.200đ** |

Tổng quãng đường là `1 + 9 + 2.5 = 12.5` km. Tổng cước là `12.000 + 142.200 + 34.000 = 188.200` đồng. Nếu nhân cả 12.5 km với đơn giá bậc 3 thì chỉ được 170.000đ vì đã áp sai giá cho 10 km đầu.

```text
12.5 km | bậc 3 | 188.200đ
```

### Vì sao dùng đơn vị 0,1 km

Đầu vào chỉ có tối đa một chữ số thập phân nên có thể biểu diễn chính xác bằng số nguyên. Ví dụ `10` thành 100, `10.1` thành 101 và `0.1` thành 1. Nhờ vậy ta có thể so sánh với các ngưỡng và trừ quãng đường mà không gặp sai số biểu diễn số thực.

Mỗi đơn vị bằng một phần mười km nên lấy số đơn vị nhân đơn giá trước rồi chia 10. Tất cả đơn giá của đề đều chia hết cho 10, vì vậy phép chia nguyên `// 10` cho đúng số đồng.

## 5. Thêm bậc mới; Big-O

### Khi thay đổi bảng cước

Thêm ngưỡng vào `LIMITS` theo đúng thứ tự tăng dần và đúng đơn vị 0,1 km. Cập nhật cả `RATES["4"]` và `RATES["7"]` sao cho mỗi danh sách có đúng `len(LIMITS) + 1` mức giá, khớp với các khoảng mới.

Ví dụ, nếu tách phần trên 30 km thành hai bậc ở 50 km, thêm `500` vào cuối `LIMITS`, xác định giá cho khoảng trên 30 đến 50 km rồi bổ sung giá trên 50 km cho cả hai loại xe. Kiểm tra lại 49.9, 50.0 và 50.1 km. Đây là ví dụ mở rộng, bảng cước của bài vẫn dùng ba ngưỡng gốc.

Hàm `tier_of` tự tra trên danh sách ngưỡng mới. Hàm tính tiền duyệt các bậc đã đi qua và `show_table` đọc dữ liệu từ bảng giá nên vẫn dùng được. Nếu viết cứng bằng chuỗi `if … elif` thì phải thêm nhánh mới, sửa điều kiện của bậc cũ và kiểm tra lại các dấu so sánh.

### Độ phức tạp

Gọi `b` là số bậc, `m` là số chuyến hợp lệ và `L` là độ dài chuỗi nhập nhiều chuyến.

| Thao tác | Thời gian | Bộ nhớ phụ | Giải thích |
|---|---|---|---|
| Tra bậc | `O(log b)` | `O(1)` | `bisect_left` tìm nhị phân trên `b - 1` ngưỡng. |
| Tính cước một chuyến | `O(b)` xấu nhất | `O(1)` | Sau khi tra bậc, cộng từng bậc đã đi hết và phần còn lại. |
| Xử lý nhiều chuyến | `O(L + m × b)` xấu nhất | `O(L + m)` | Tách chuỗi, tính cước và lưu các bộ kết quả trước khi in. |

Bảng hiện tại chỉ có 4 bậc cố định nên thời gian tính cước cho một quãng đường đã chuyển đổi là hằng số. Bộ kiểm tra gốc đạt đủ 4 mục, gồm xử lý 100.000 chuyến trong giới hạn 2 giây và kiểm tra menu tự động.
