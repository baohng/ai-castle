# Problem brief: Xử lý hóa đơn đầu vào, Minh Phát

## Người liên hệ: chị Hạnh (kế toán trưởng) · Ngày: 4/12/2026 · Bản nháp để chị xác nhận

1. Vấn đề (theo lời chị Hạnh)
Phòng kế toán xử lý hóa đơn đầu vào bằng tay. Việc dồn vào cuối tháng nên hai nhân viên thường phải ở lại tối. Xử lý tay cũng gây sai sót: tháng 8 một hóa đơn 48 triệu bị nhập hai lần và bị thanh toán hai lần, mất gần hai tháng mới đòi lại. Anh Minh đồng ý tìm giải pháp chính vì sự cố này.
→ Vấn đề không chỉ là "nhập chậm" mà là chậm + sai, và cái sai có thể làm mất tiền.

2. Quy trình hiện tại
Nhà cung cấp gửi email về hộp thư chung → Thảo/Quân tải hóa đơn → xác định hóa đơn thuộc đơn đặt hàng nào → nhập vào MISA → cuối tháng chị Hạnh kiểm lại, đối chiếu công nợ, đóng sổ.

Khối lượng: khoảng 300–400 hóa đơn/tháng (chị ước)
Hóa đơn bán ra không nằm trong phạm vi (đã xuất tự động từ phần mềm)
Chưa có: thời gian mỗi hóa đơn, bước nào lâu nhất, ngày đóng sổ hiện tại

3. Thành công nghĩa là gì

Nhân viên không còn phải làm thêm giờ cuối tháng (chị nói)
Không còn thanh toán trùng (chị nói)
Đề xuất đo: số phút mỗi hóa đơn, số lỗi mỗi tháng, ngày đóng sổ. Cần đo trước 1–2 tuần làm mốc so sánh.

4. Dữ liệu và quyền truy cập

Hóa đơn đến qua email (hộp thư chung phòng kế toán)
Nội dung: hóa đơn GTGT tiêu chuẩn (MST, ký hiệu, số, ngày, dòng hàng, thuế suất, tổng)
MISA có chức năng nhập từ Excel (chị đã dùng cho danh mục hàng hóa; chưa kiểm với hóa đơn)
Mẫu hóa đơn: có, nhưng cần anh Minh đồng ý trước khi gửi

5. Ràng buộc

Giá nhập là bí mật kinh doanh, một số nhà cung cấp cho giá riêng
Không ghi thẳng vào MISA khi chưa có người duyệt: chị Hạnh ký và chịu trách nhiệm quyết toán thuế
Chưa có: ngân sách, hạn chót

6. Những người liên quan

Người	Vai trò
Anh Minh (giám đốc)	Người khởi xướng; duyệt chuyện chia sẻ dữ liệu; có lẽ là người duyệt tiền
Chị Hạnh	Đề xuất, chịu trách nhiệm số liệu, người xác nhận brief này
Thảo, Quân	Người dùng hằng ngày

7. Rủi ro / trường hợp khó

Hóa đơn trùng: cùng nhà cung cấp + ký hiệu + số hóa đơn = một hóa đơn
Hóa đơn điều chỉnh / thay thế: số khác nhưng sửa hóa đơn cũ; chục mấy cái mỗi tháng; chỗ hay nhầm nhất hiện nay
Đọc sai số tiền / thuế suất mà không ai phát hiện

8. Câu cần hỏi tiếp

Hóa đơn đến dưới dạng file gì (PDF, ảnh, file khác đính kèm)?
Bước nào mất thời gian nhất? Dò đơn đặt hàng thế nào, đơn đặt hàng nằm ở đâu?
Số hóa đơn chính xác tháng gần nhất?
Ngân sách, ai duyệt, cần có khi nào?
Có quy định gì về việc đưa dữ liệu ra dịch vụ bên ngoài?
Ai quản lý email / máy chủ, ai cấp quyền?
Thảo và Quân nghĩ sao về thay đổi này?
Vì sao brief này được điểm


## Attention
Không có giải pháp nào trong brief. Brief mô tả vấn đề để khách ký xác nhận. Giải pháp là tài liệu sau.
Tách rõ "chị nói" với "giả định" / "chưa có". Khách đọc sẽ sửa được ngay chỗ sai, và người đọc biết con số nào đáng tin.
Mục 8 biến chỗ thiếu thành điểm. Bạn chưa hỏi về định dạng file, nhưng ghi nó vào "câu cần hỏi tiếp" cho thấy bạn biết nó quan trọng. Với một brief thật, phần này còn là lý do để có buổi gặp thứ hai.
Mỗi mục có con số hoặc tên người khi có thể: 48 triệu, 300–400, anh Minh, Thảo/Quân.

Nếu chấm theo checklist, bản này được khoảng 10/14. Phần còn thiếu là quy trình chưa có thời gian, thành công chưa có con số cụ thể, chưa có ngân sách và hạn chót. Những thứ đó chỉ có được bằng cách hỏi thêm.

Nếu đã hỏi đủ 5 câu xương sống, brief sẽ thay đổi ở hai chỗ lớn:

Mục 1 đổi trọng tâm: thời gian chủ yếu mất ở khâu dò đơn đặt hàng (3/5 phút), không phải khâu gõ.
Mục 4 có một dòng làm đổi cả giải pháp: 70% hóa đơn kèm file XML, đọc bằng code là được, không cần AI.

Đó là lý do brief chỉ nên viết sau khi hỏi xong, chứ không viết song song với việc nghĩ giải pháp.