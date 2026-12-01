Phân tích đầu vào và đầu ra
- Hàm discounted_price nhận giá sản phẩm và phần trăm giảm giá, trả về giá sau khi giảm.
- Hàm apply_discount_in_place nhận danh sách giá và phần trăm giảm giá, sau đó cập nhật trực tiếp giá trong danh sách ban đầu, không trả về danh sách.
- Hàm discounted_copy nhận danh sách giá và phần trăm giảm giá, trả về một danh sách mới chứa giá sau giảm, không làm thay đổi danh sách gốc.
- Hàm total_after_discount nhận danh sách giá và phần trăm giảm giá, trả về tổng tiền sau khi giảm.
 Phân tích công thức tính giá

Giá sau giảm được tính bằng giá gốc nhân với phần trăm còn lại sau khi giảm, sau đó chia cho 100.

Sử dụng phép chia nguyên để lấy phần nguyên, không làm tròn lên.

Tiếp theo, làm tròn giá xuống hàng nghìn gần nhất. Giá cuối cùng không được thấp hơn 1.000 đồng.

Ví dụ với mức giảm 15%:
- Giá 259.000 đồng còn 220.000 đồng.
- Giá 99.000 đồng còn 84.000 đồng.
- Giá 1.500 đồng còn 1.000 đồng.
 Phân tích bộ nhớ

Hàm apply_discount_in_place sửa trực tiếp từng phần tử trong danh sách ban đầu. Không tạo danh sách mới nên tiết kiệm bộ nhớ.

Hàm discounted_copy tạo một danh sách mới để lưu kết quả. Danh sách ban đầu vẫn được giữ nguyên, vì vậy cần thêm bộ nhớ để lưu các phần tử mới.

Hàm total_after_discount chỉ sử dụng một biến tổng để cộng dồn giá sau giảm. Không cần tạo danh sách mới.

 Phân tích kiểm tra phần trăm giảm giá

Nếu có 200.000 sản phẩm, hàm discounted_copy gọi discounted_price 200.000 lần. Vì vậy, việc kiểm tra phần trăm giảm giá trong discounted_price cũng được thực hiện 200.000 lần.

Việc kiểm tra này không làm thay đổi độ phức tạp Big-O vì mỗi lần kiểm tra chỉ thực hiện một số thao tác cố định.

Nếu phần trăm giảm giá không hợp lệ, chương trình báo lỗi trước khi xử lý danh sách. Hàm apply_discount_in_place kiểm tra phần trăm trước vòng lặp nên danh sách không bị giảm giá một phần rồi mới báo lỗi.

 Phân tích độ phức tạp Big-O
- discounted_price có độ phức tạp thời gian O(1) và bộ nhớ phụ O(1), vì chỉ tính toán một sản phẩm.
- apply_discount_in_place có độ phức tạp thời gian O(n) và bộ nhớ phụ O(1), vì duyệt qua danh sách nhưng không tạo danh sách mới.
- discounted_copy có độ phức tạp thời gian O(n) và bộ nhớ phụ O(n), vì phải duyệt qua danh sách và tạo thêm một danh sách mới.
- total_after_discount có độ phức tạp thời gian O(n) và bộ nhớ phụ O(1), vì chỉ duyệt danh sách và sử dụng một biến tổng.
 Tại sao không dùng discounted_copy trong apply_discount_in_place?

Nếu sử dụng discounted_copy rồi ghi đè kết quả vào danh sách ban đầu, chương trình sẽ tạo thêm một danh sách mới có cùng số lượng phần tử.

Điều này gây tốn bộ nhớ không cần thiết. Vì yêu cầu của apply_discount_in_place là cập nhật trực tiếp danh sách ban đầu nên cần dùng vòng lặp để thay đổi từng phần tử.