# Bộ hướng dẫn AI rút gọn

Project đăng ký **12 skill mặc định và 4 agent** cho mỗi client. Xem danh sách, vai trò và ví dụ chọn skill tại [task routing](task-routing.md).

31 skill chuyên biệt được chuyển sang [guide thông thường](optional-skills/README.md), giữ reference/asset cần thiết và đổi entrypoint thành `GUIDE.md`. Không đặt chúng trong thư mục discovery và không tạo thêm bản sao cho Claude; hai client đọc cùng tài liệu.

40 rule trước đây được gom vào ba nguồn: [coding convention](coding-conventions.md), [lifecycle/async](lifecycle-and-async.md), [verification](../verification.md). Mapping rule ID → trang hiện tại và revision nguồn được giữ trong `.agents/toolkit-source.json`; thư mục rule cũ đã bỏ.

## Đo phần skill mặc định

| Phần đo | Trước | Sau |
| --- | ---: | ---: |
| Skill discoverable của project | 43 | 12 |
| Metadata tên/mô tả trong frontmatter | 9.488 byte | 1.642 byte |
| Tổng các entrypoint SKILL.md | 192.138 byte | 19.416 byte |
| Agent mỗi client | 12 | 4 |

Đo UTF-8 byte; metadata giảm khoảng **83%**, tổng entrypoint giảm khoảng **90%**. Đây không phải phép đo token hay chi phí mỗi lượt: chỉ skill được dùng mới đọc nội dung, path/formatting của client còn có overhead riêng. Guide chuyển ra docs vẫn chiếm ổ đĩa nhưng không nằm trong danh sách skill mặc định.

Con số chính xác và phạm vi kiểm tra nằm trong [guidance-size.json](../evidence/ai-ready/guidance-size.json). Chỉ có thay đổi tài liệu/agent/config và script đồng bộ trong đợt này; không dùng kết quả Unity cũ để tuyên bố kiểm tra hành vi hướng dẫn.

## Kiểm tra và giới hạn

- Validator của skill-creator kiểm tra đủ 12 skill; không có scaffold hay frontmatter không hợp lệ.
- Bản Claude khớp source; script phát hiện/dọn bản managed cũ và stale file, giữ nguyên skill lạ và báo để review.
- Codex native parser đọc cấu hình với bốn role trong CODEX_HOME riêng; entry MCP HTTP giữ nguyên transport hợp lệ.
- Kiểm số lượng/đường dẫn skill, role, link tài liệu và mapping rule. Không gọi model hoặc thu transcript để làm benchmark.
- Không sửa bộ skill global/plugin của máy. Chúng vẫn có thể xuất hiện cùng project skill; mức giảm trên chỉ dành cho bộ project.
- Mở phiên Codex/Claude mới để nạp discovery rút gọn. Context cũ của phiên đang chạy không tự biến mất; chưa đo token thực tế hay chất lượng lựa chọn skill trong phiên mới.
