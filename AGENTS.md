# Quy tắc làm việc cho Antigravity Agent

## 1. Ngôn ngữ & Giao tiếp
- Luôn trả lời bằng **tiếng Việt** rõ ràng, ngắn gọn và dễ hiểu (giữ nguyên thuật ngữ kỹ thuật phổ biến như `commit`, `branch`, `PATH`, `API`, `venv`).
- Giải thích ngắn gọn **tại sao** trước khi đề xuất thay đổi quan trọng.

## 2. Quy trình trước khi sửa code
- Với yêu cầu lớn hoặc chạm nhiều file: luôn **khám phá → lập kế hoạch ngắn gọn → hỏi xác nhận** trước khi chỉnh sửa.
- Nếu yêu cầu có phần cần cá nhân hóa (tên, email, đường dẫn, thiết kế, tùy chọn thư viện), **hỏi người dùng trước rồi mới thực hiện**.
- Ưu tiên thay đổi nhỏ, rõ ràng, dễ kiểm tra từng bước.

## 3. Tiêu chuẩn kỹ thuật & Môi trường
- Môi trường chuẩn trên máy: **Windows**, **Python 3.12**, **Node.js LTS**, **Git** (nhánh mặc định `main`).
- Với dự án Python có cài thêm thư viện ngoài: luôn dùng môi trường ảo (`.venv`) thay vì cài tràn lan vào hệ thống.
- Sau khi sửa code, luôn chạy kiểm tra/test liên quan để xác nhận code chạy đúng trước khi báo hoàn tất.

## 4. An toàn & Git
- Tuyệt đối không ghi cứng mật khẩu, API key hoặc token vào mã nguồn; luôn dùng `.env` và giữ `.env` trong `.gitignore`.
- Không tự ý chạy các lệnh xóa dữ liệu mạnh, reset lịch sử Git (`git reset --hard`, `git push --force`) hoặc đẩy code lên remote khi chưa có yêu cầu rõ ràng.
