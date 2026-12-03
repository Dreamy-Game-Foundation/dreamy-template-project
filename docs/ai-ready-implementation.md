# Tiến độ AI-ready template — 2026-12-03

Phạm vi local đã triển khai theo plan, điều chỉnh theo yêu cầu: **chỉ agent, skill, rule và convention Unity/C#; không kèm runtime toolkit, harness, hooks hoặc lệnh gọi model**. Chưa publish package hay dựng registry production.

## Đã làm

- Thêm AGENTS/CLAUDE ngắn, convention MVP/DI/SOLID/UniTask/EventBus/data ownership và quy trình tìm package organization trước khi viết feature mới.
- Tách README thành các trang theo chủ đề; README từ 42.235 byte xuống 2.645 byte (44 dòng). Chưa đo token hoặc benchmark hành vi phiên AI mới.
- Sau rút gọn: 12 skill mặc định và 4 agent; 31 hướng dẫn chuyên biệt chuyển thành tài liệu ngoài discovery. Luật gom vào coding convention, lifecycle/async và verification. Nguồn trong `.agents`/`.codex`, adapter Claude trong `.claude`; compatibility snapshot giữ provenance và phải đối chiếu source hiện tại. Không tự spawn specialist. Xem [kết quả rút gọn](agents/compact-guidance.md).
- Có script đồng bộ skill giữa hai client; không copy toàn bộ toolkit. `.dreamy-codex`, `Tools/dreamy-kit` và wrapper toolkit không có trong kết quả cuối.
- Catalog 21 package từ sandbox, bao gồm daily reward, missions, tutorial, localization; ghi source commit/fingerprint và trạng thái chưa xác minh tương thích. README package nguồn có bản đồ API 3–5 thao tác khi source đủ, asmdef và dependency; không bịa API chỉ để đủ số lượng.
- Có ba manifest fragment Git pin cho foundation/UI/economy; bổ sung Physics2D mà DOTween cần, được phát hiện qua consumer tối thiểu.
- Bản vá package được sửa trước trong `dreamy-package-sandbox/LocalPackages`, sau đó đồng bộ đúng phần liên quan: DataConfig 1.0.2 local khai UniTask; Settings/Shop 0.3.1 local khai Economy/Feedback; UI có Input System dependency, asmdef và Esc phân nhánh input mode, null-check keyboard. Giữ công việc button feedback dở của sandbox.
- Template vendored DataConfig patch để không phụ thuộc release chưa tồn tại; UI template giữ 1.1.0 + patch, không copy toàn bộ UI 1.2.0 đang dirty trong sandbox. Không đổi runtime API ngoài phần input đã nêu.
- UniTask/DOTween pin hash đã resolved, giữ nguyên nguồn DOTween hiện tại. Chưa quyết định license/nguồn phân phối mới.
- Dọn 8 backup config và `.meta`; bỏ tracked IDE state, giữ cấu hình VS Code dùng chung trong `docs/ide/vscode` và thêm ignore.
- Sample nhập vào `_Feature` đổi tên theo Shop/Settings/Economy/Feedback, giữ GUID và cập nhật code/test paths. README ghi version import lịch sử và owner tùy biến. 136/138 GUID được giữ; hai GUID bỏ đi thuộc thư mục bọc rỗng và không có asset tham chiếu.
- MCP pin 2.0.1, UPM resolve/compile được; thêm `.mcp.json` Claude. Bỏ entry Codex cũ thiếu cả URL/command gây rủi ro `invalid transport`; config hiện tại được Codex CLI 0.172.0 đọc thành công trong môi trường tách khỏi global config.
- Có hướng dẫn scoped registry và landscape, nêu đầu vào/cách verification cần thiết.

## Kiểm tra

| Kiểm tra | Kết quả |
| --- | --- |
| Template EditMode, `Dreamy.Template.Tests` | **34/34 pass** |
| Template PlayMode, input + Shop integration | **6/6 pass** |
| Consumer tối thiểu, New Input System only | **3/3 input tests pass**: Esc đóng panel, phím khác không đóng, không có keyboard không ném lỗi |
| Consumer sạch, import Settings/Shop | **Compile pass**, resolve 34 package; không dùng Assets của template |
| Codex config trong CODEX_HOME riêng | **Parse pass**, chỉ có HTTP MCP đã khai transport đầy đủ |
| Claude skill copy | **Khớp nguồn** qua `Tools/sync-ai-skills.py --check` |
| Serialized sample references | GUID asset được giữ; test prefab/Addressables liên quan thuộc suite template pass |

Chi tiết và fingerprint source: [verification.json](evidence/ai-ready/verification.json). Đây là bản ghi kiểm tra trực tiếp, không phải receipt của harness. XML/log gốc được giữ tạm tại `/tmp`; báo cáo không thu transcript hoặc token/credential.

Lượt EditMode rộng ban đầu có 320/327 pass: một lỗi thuộc fixture input mới ở trạng thái ban đầu, còn các lỗi ở `PanelPresenterTests`/Debugger startup. Fixture input đã được thay bằng InputTestFixture trong PlayMode và nghiệm thu riêng như trên. Chưa chứng minh nguyên nhân hoặc sửa các lỗi của suite rộng; không công bố toàn bộ suite xanh. Các lần thử fixture không hợp lệ/compile lỗi trước đó không được dùng làm bằng chứng thành công.

## Phần còn chờ bên ngoài / chưa nghiệm thu

- **Registry:** cần endpoint, owner, auth/publish và storage của tổ chức. Hiện chỉ chuẩn bị manifest và quy trình; chưa publish artifact hay migration sang endpoint giả.
- **Release package:** các bản vá sandbox chưa commit/tag/publish lên repo organization. Số version patch là local; cần release review ở nguồn trước khi consumer lấy qua registry/Git tag.
- **DOTween:** lead chốt nguồn và quyền phân phối nếu đổi vendor/mirror; pin hash hiện tại không tự giải quyết quyền publish lại.
- **Live client/MCP:** server local tại 24340 chưa chạy khi probe, nên chưa kiểm tra tool discovery/RQL/C# execution hoặc phiên mới Claude/Codex thật. File cấu hình tồn tại không chứng minh kết nối live.
- **Platform/UI:** chưa chạy Legacy-only, Android Back trên thiết bị hoặc landscape visual matrix; chưa tạo landscape prefab. Hướng dẫn đã ghi các bước và ma trận cần chạy khi làm layout.

## Tiếp tục

1. Review/publish patch từ sandbox, thay vendored/local patch bằng revision release đã xác minh khi có.
2. Khi registry được cấp, làm clean-consumer verification rồi mới chuyển manifest template.
3. Bật server MCP cho đúng project và mở phiên mới của hai client để kiểm tra integration live.
4. Nếu muốn nghiệm thu toàn suite, chẩn đoán riêng lỗi lifecycle/Debugger đã quan sát; không coi chúng là đã sửa bởi bản vá input.
