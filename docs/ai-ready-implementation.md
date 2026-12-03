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

## Tiếp tục sau commit 612fc42

- Tái hiện EditMode: **320/325**, năm lỗi còn lại ở presenter fixture; lỗi Debugger startup trước đó không tái hiện. Fixture đang kiểm OnEnable/OnDisable ở EditMode và dùng lại counters. Đã chuyển sáu test sang PlayMode, giữ assertion/GUID và reset state trong SetUp; không đổi runtime UI.
- Sau sửa: **319/319 EditMode pass**. Lượt PlayMode có graphics bật (OpenGL, RTX 3050): **131/136 pass**; sáu presenter test, ba input test và template integration đều pass.
- Năm lỗi PlayMode còn lại thuộc Debugger 0.1.7: hold-feedback capture, hamburger khi pause, HUD grip bounds, console toolbar height, gallery viewport. Chưa chẩn đoán/sửa các lỗi đó trong scope UI/input patch; không công bố toàn suite xanh. Lượt no-graphics có nhiều lỗi render hơn và không được dùng thay bằng chứng graphics-enabled.
- **Legacy-only consumer compile pass**. Consumer riêng dùng UPM tarballs của DataConfig 1.0.2, Settings/Shop 0.3.1 và UI 1.2.1 đã commit cũng compile pass. Artifact UI được tạo bằng git archive, không chứa button feedback WIP.
- Đã commit các phần thuộc đợt này ở **20 repo package** và con trỏ package trong sandbox; giữ thay đổi prefab/font/ProjectSettings/button feedback của công việc khác. UI source patch tăng version lên 1.2.1, template vẫn dùng 1.1.0 + patch có chủ đích. Chưa tag hoặc push.
- Đã thử **MCP live** ở đúng project/Unity 6000.4.12f1: 13 tool được expose, `rql-query` đọc scene và Console, `csharp-exec` đọc identity/compile state thành công. Scene sạch, Editor không compile và không Play. Plugin có một Error log về đường dẫn chứa dấu cách; các tool vẫn chạy được, không sửa plugin hoặc di chuyển project để che diagnostic này. Đóng Editor do CLI tạo sau khi kiểm tra.

Kết quả/fingerprint: [followthrough.json](evidence/ai-ready/followthrough.json), [MCP live](evidence/ai-ready/mcp-live.json). Local commit/artifact ledger: [release-preparation.json](packages/release-preparation.json); tarballs ở `/tmp/dreamy-ai-package-artifacts`. Native client config và MCP protocol đã kiểm; chưa gọi model hay mở phiên Claude/Codex mới để benchmark discovery.

## Phần còn chờ bên ngoài / chưa nghiệm thu

**Theo yêu cầu mới: hoãn mọi sửa đổi package và Debugger.** Các commit local trước đó được giữ nguyên; đợt tiếp tục hiện tại chỉ thay template docs/config/checks, không thay package hay chuyển registry.

- **Registry:** cần endpoint, owner, auth/publish và storage của tổ chức. Hiện chỉ chuẩn bị manifest và quy trình; chưa publish artifact hay migration sang endpoint giả.
- **Release package:** các bản vá đã commit local và đóng tarball kiểm tra; chưa tag/push/publish lên organization. Cần release review trước khi consumer dùng qua registry/Git tag.
- **DOTween:** lead chốt nguồn và quyền phân phối nếu đổi vendor/mirror; pin hash hiện tại không tự giải quyết quyền publish lại.
- **Live client/MCP:** MCP protocol/tool discovery/RQL/C# đã chạy trực tiếp với server local 24340. Chưa kiểm tra phiên mới Claude/Codex thật; không dùng protocol pass để khẳng định native client đã nạp mọi skill.
- **Platform/UI:** Legacy-only compile đã pass; chưa chạy Android Back trên thiết bị hoặc landscape visual matrix; chưa tạo landscape prefab. Hướng dẫn đã ghi các bước và ma trận cần chạy khi làm layout.

## Tiếp tục

1. Phần template: chạy `python3 Tools/check-ai-docs.py` và `python3 Tools/sync-ai-skills.py --check`. GitHub workflow đã cấu hình chạy cùng lệnh, chưa có hosted run trong phiên này.
2. Dùng [ba ví dụ tra cứu](agents/task-examples.md) để thêm panel/config-save/feature theo package-first. Đây là walkthrough từ source, không phải kết quả phiên model độc lập.
3. Mở phiên mới của hai client để kiểm tra skill discovery/integration khi cần nghiệm thu native client; không tự gọi model nền. MCP protocol đã được probe trực tiếp.
4. Khi người dùng tiếp tục nhánh package: review/publish local candidates, chẩn đoán riêng năm lỗi Debugger và triển khai registry sau khi có endpoint/auth. Hiện hoãn, không tự thực hiện.

## Kiểm tra chỉ thuộc template

- Thêm `Tools/check-ai-docs.py`, Python 3.11+ dùng standard library, chỉ đọc nội bộ repo: selection và bản sao skill/agent, path/transport MCP, link Markdown local, quickstart/catalog/release metadata và Git pin của shared manifest presets.
- Thêm workflow `.github/workflows/ai-docs.yml` với quyền contents read; không cài Unity, không gọi model/network trong script, không thêm runtime toolkit/harness. Checkout action cần network trong hosted CI; script kiểm tra không cần.
- Local pass trên repo và bản sao tạm portable. Thử sáu tình huống hỏng: link thiếu, skill Claude lệch source, entry MCP thiếu transport, agent adapter lệch instruction, duplicate package ID, thư mục skill ngoài selection. Tất cả được phát hiện, file trong bản sao không bị script thay đổi.
- Workflow YAML parse pass và đúng hai lệnh check. Chưa push hoặc chạy GitHub Actions, chưa xác nhận hiệu quả lựa chọn skill trong phiên model mới. Không chạy Unity tests cho thay đổi tài liệu/script này.

## Onboarding trên clone sạch

- Clone local từ Git tại commit `9bf0c32` sang thư mục tạm riêng, không có Library, runtime toolkit hoặc sandbox bên cạnh. Chạy hai check bằng đường dẫn tuyệt đối từ cwd khác: pass, checkout không bị thay đổi.
- Config Codex lấy từ clone được parser đọc trong CODEX_HOME riêng: pass, chỉ endpoint project được liệt kê và bốn role file resolve được. Không dùng account config/global toolkit làm dependency cho phép kiểm này.
- Rà lại hướng dẫn cài đặt/package overview, sửa thông tin lịch sử còn trình bày như hiện tại: UniTask/DOTween đã pin hash, MCP hiện là 2.0.1, DataConfig và Settings/Shop là các bản local patch. Không thay manifest hay source package.
- Thêm [hướng dẫn máy/game mới](agents/new-project.md): file ẩn cần giữ, dependency tooling tùy chọn, context theo tác vụ và cổng MCP riêng cho mỗi game.
- Đây là nghiệm thu file/config portable, không phải Unity compile trên clone, quyền tải package, discovery/behavior của phiên model mới hoặc CI hosted. Bằng chứng ở [clean-clone.json](evidence/ai-ready/clean-clone.json).

## Unity import trên clone không có cache project

Lượt kiểm tra tiếp theo phát hiện lỗi first-open tại baseline `6587faf`: ProjectSettings đã commit `UNITY_MCP_READY` và `UNITY_MCP_DEPS_61` trong khi DLL `Assets/Plugins/NuGet` bị ignore. Clone chưa có DLL nhưng gate đã mở nên compile MCP báo thiếu System.Text.Json/ReflectorNet/McpPlugin/R3 trước khi resolver có thể chạy.

Sửa chỉ ở template: bỏ các marker restore khỏi ProjectSettings lưu trong Git, giữ nguyên define khác. Plugin tự thêm lại marker sau khi restore thành công. Không đổi package, manifest, lock hoặc version. Editor chính đang mở giữ state cục bộ trên đĩa; bản portable được stage riêng để không ép Editor của người dùng recompile. Sau commit có thể thấy diff ProjectSettings chỉ chứa marker local đã restore, không phải bản vá còn thiếu.

Thêm regression vào `Tools/check-ai-docs.py`: bắt cờ ready khi không có DLL NuGet. CI chạy khi ProjectSettings thay đổi. Có DLL chưa chứng minh đầy đủ/đúng version; kết quả Unity/test mới là bằng chứng runtime tương ứng. Hướng dẫn first-open cập nhật cách phân biệt marker local với cấu hình chia sẻ.

Kết quả cuối: clone candidate đã restore dependency, **34/34 EditMode** và **12/12 PlayMode liên quan** pass; package source không thay đổi. Cache UPM/NuGet chung của hệ thống có thể được dùng lại, không coi đây là test mạng/cache trống hoàn toàn.

Các lần test bị ngắt không có XML không tính là pass. Kết quả đầy đủ, source fingerprint, cache scope và giới hạn ở [clean-unity-consumer.json](evidence/ai-ready/clean-unity-consumer.json). Không dùng kết quả clone để suy ra toàn bộ suite Debugger hay native device đã đạt.
