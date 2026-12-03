# Workflow cho AI

Template giữ 12 skill mặc định, 4 agent và ba trang convention Unity/C#; guide chuyên biệt mở theo tác vụ. Không kèm harness/CLI runtime/hooks.
Nguồn/revision ghi ở `.agents/toolkit-source.json`. Dùng tool sẵn có của client và Unity Editor.

1. Đọc AGENTS, kiểm tra Git status và owner. Giữ các thay đổi của công việc khác.
2. Tra package-first/catalog rồi manifest, lock, asmdef và source đúng version. Compatibility tham khảo ở `.agents/compatibility/dreamy-packages.json`; drift với source hiện tại phải được ghi rõ.
3. Chọn 1–3 skill trong `.agents/skills` (Codex) hoặc `.claude/skills` (Claude); xem [task routing](task-routing.md) để chọn convention/guide liên quan.
4. Sửa nhỏ theo convention. Package source sửa trong sandbox, đồng bộ patch có chọn lọc về template; không sửa PackageCache.
5. Code C# → Unity refresh/compile + Console. Logic thuần → EditMode test liên quan; lifecycle/async/scene → PlayMode; UI → ảnh thật và ma trận responsive; build/input platform → kiểm tra platform thích hợp.
6. Không chạy batchmode vào project đang mở. Không broad reimport hoặc save scene ngoài phạm vi tác vụ.
7. Review diff, GUID, serialized reference, asmdef/dependency. Báo pass/fail/degraded/not-run kèm version/phạm vi và phần chưa chứng minh.
8. Việc kéo dài nhiều phiên: ghi tiến độ, thay đổi, kiểm tra và bước kế tiếp vào tài liệu task/checkpoint, cập nhật complete/cancelled khi kết thúc. Không cần CLI chuyên dụng.

Không thu transcript, gọi model nền, tự spawn agent hoặc tự động nâng skill. Chỉ dùng delegation khi người dùng yêu cầu. Không coi file cấu hình MCP hay skill đã copy là bằng chứng client đã nạp hoặc Editor đã kết nối.
