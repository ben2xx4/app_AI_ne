# Changelog UI

## 2026-05-31
- Yêu cầu đăng nhập hoặc đăng ký trước khi người dùng gửi câu hỏi cho Trợ lý AI.
- Khi khách chưa đăng nhập bấm CTA hỏi AI, hệ thống chuyển sang workspace `Trợ lý AI`, mở form tài khoản và giữ sẵn nội dung câu hỏi để gửi sau khi đăng nhập.
- Xóa form đăng nhập/đăng ký khỏi sidebar và xóa avatar chat nổi; tài khoản và hội thoại được gom vào workspace `Trợ lý AI`.
- Backend `/chat/query` yêu cầu Bearer token được cấp từ `/auth/login` hoặc `/auth/register`, tránh bỏ qua bước đăng nhập bằng cách gọi API trực tiếp.
- Form tài khoản hiển thị lỗi backend thân thiện; email đã tồn tại sẽ được hướng dẫn chuyển sang tab đăng nhập thay vì hiện thông báo HTTP `409 Conflict` thô.

## 2026-05-30
- Tinh chỉnh giao diện Streamlit theo hướng sáng, rõ ràng và dịu mắt hơn.
- Giảm gradient, shadow mạnh và các mảng màu tối/cam nổi bật.
- Chuẩn hóa card, nút, tab, input, bảng dữ liệu, chat message và avatar chat nổi theo palette trung tính với màu nhấn xanh dịu.
- Cấu trúc lại dashboard theo hướng card-based hiện đại hơn: KPI 5 pipeline có icon SVG lớn, quick start thành ô chức năng rõ ràng, sidebar chuyển sang nút điều hướng có icon Material.
- Đổi màu nhấn chính từ teal/xanh lá sang indigo dịu để giao diện bớt chói và chuyên nghiệp hơn.
- Thay icon SVG inline trong các card bằng icon CSS thuần để tránh lỗi Streamlit chỉ hiển thị nền icon mà thiếu nét vẽ.
- Không đổi logic dữ liệu, API hoặc luồng thao tác chính.
