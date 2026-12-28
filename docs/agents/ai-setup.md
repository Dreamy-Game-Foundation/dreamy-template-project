# Claude, Codex và Unity MCP

Template chỉ chứa 12 skill mặc định, 4 agent và convention cho Unity/C#; **không có runtime CLI, harness hoặc hooks**. 31 guide chuyên biệt nằm trong docs, ngoài discovery. Revision/selection nguồn trong `.agents/toolkit-source.json`.

Máy/game mới: theo [onboarding portable](new-project.md). Bộ file AI được mang theo Git; không cần cài toàn bộ toolkit global. Kiểm tra clone không thay thế Unity import hoặc phiên model mới.

## Codex

Đọc AGENTS và `.agents/skills`; specialist instructions nằm trong `.codex/agents`. Chỉ dùng specialist khi người dùng yêu cầu delegation. Luật được gom vào [coding convention](coding-conventions.md), [lifecycle/async](lifecycle-and-async.md), [verification](../verification.md); compatibility snapshot là dữ liệu tham khảo theo commit cũ, cần đối chiếu catalog/source cài hiện tại.

MCP HTTP khai bằng `url` tại `[mcp_servers.ai-game-developer]` trong `.codex/config.toml`. Mỗi entry phải có transport đầy đủ: URL cho HTTP hoặc command cho stdio. Không giữ entry server cũ chỉ có `enabled = false` mà thiếu cả URL/command: một số trình đọc cấu hình báo `invalid transport` trước khi kiểm tra enabled.

Kiểm tra parse không gọi model: `codex mcp list`. Kết quả này chưa chứng minh server Unity đang chạy. Server kế thừa từ cấu hình global có thể vẫn được liệt kê dù project đã bỏ entry cũ; không chỉnh global ngoài phạm vi project.

## Claude Code

CLAUDE.md import AGENTS; `.claude/skills` là bản copy portable từ `.agents/skills`, `.claude/agents` chứa specialist adapter. Sau cập nhật skill chạy `python3 Tools/sync-ai-skills.py`, kiểm tra bằng `--check`. Không sửa hai bản skill độc lập. Script chỉ dọn bản Claude cũ thuộc danh sách project quản lý; gặp skill lạ sẽ báo để tránh xóa công việc ngoài scope. Mở phiên mới để nạp danh sách rút gọn. Skill global/plugin vẫn có thể xuất hiện và không được thay đổi trong đợt này.

`.mcp.json` khai HTTP endpoint cùng cổng với Codex. Khi phiên mới nạp cấu hình, xác minh bằng danh sách MCP/skill của client; file tồn tại chưa chứng minh client đã trust/nạp server.

Kiểm local mới nhất: `claude mcp get ai-game-developer` đọc đúng project config/type/URL nhưng báo **Pending approval**. Mở Claude Code tại project và duyệt MCP project bằng giao diện native của Claude trước khi kiểm kết nối; không sửa trust global hoặc dùng cờ bỏ qua permission để thay thao tác này. Đây là trạng thái riêng của client trên máy, không phải lỗi transport. Codex đã đọc HTTP config và dùng RQL/C# thành công trong phiên hiện tại; chưa có benchmark model độc lập cho hai client.

## Unity MCP

[Manifest](../../Packages/manifest.json) và [lock](../../Packages/packages-lock.json) cùng ghi Unity MCP **2.3.0**. Đã thêm config Claude và giữ endpoint local `http://127.0.0.1:24340/mcp`; mỗi project mở đồng thời phải dùng cổng riêng.

Lần import đầu: để dependency resolver khôi phục NuGet trước khi bật gate của MCP. `UNITY_MCP_READY`/`UNITY_MCP_DEPS_*` được plugin tự ghi vào ProjectSettings sau restore; baseline Git bỏ các cờ này vì `Assets/Plugins/NuGet` không được commit. Cờ tồn tại không chứng minh DLL có trên máy mới. Không commit các marker sinh tự động từ máy đã cài dependency; xem [first-open](../getting-started.md).

Mở **Window → AI Game Dev**, cấu hình Custom/local HTTP theo plugin và endpoint đã chọn. Không tự bật auto-generated skills. Không commit UserSettings cá nhân hoặc token. Khi server đã hoạt động, mở phiên client mới và kiểm tra:

1. Project path/Unity version phải là project cần sửa; kiểm tra scene dirty, prefab stage và Console trước mutation.
2. Đọc scene/Console; xác minh tool list thực tế, RQL và C# execution nếu được plugin expose.
3. Chạy truy vấn chỉ đọc/C# vô hại rồi compile/test phù hợp. Không dùng tool tồn tại làm bằng chứng gameplay đúng.

Unity compile/UPM resolve pass không chứng minh kết nối hai client hoặc license/tool visibility. Phần chưa chạy được phải ghi `not-run` trong báo cáo.

Rollback MCP: revert delta manifest/lock của lần nâng về bản 1.17.0 cùng client config tương ứng; để UPM resolve lại. Không dùng cache hoặc lock tự chỉnh làm bằng chứng version đã cài.

## Bằng chứng local 2026-12-03

Đã launch Editor tạm qua CLI và probe MCP trực tiếp: đúng project, compile idle, 13 tool; RQL đọc scene/Console và C# đọc identity thành công. Plugin ghi một Error về path có dấu cách nhưng các phép đọc vẫn thành công. Đã đóng Editor do tác vụ tạo. Đây là protocol smoke, chưa phải phiên mới của hai client; xem [evidence](../evidence/ai-ready/mcp-live.json).
