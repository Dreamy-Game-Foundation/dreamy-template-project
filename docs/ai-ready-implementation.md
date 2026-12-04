# Tiến độ AI-ready template — 2026-12-03

Phạm vi triển khai: **chỉ agent, skill, rule và convention Unity/C#; không kèm runtime toolkit, harness, hooks hoặc lệnh gọi model**. Đã chọn GitHub + manifest preset, hỗ trợ private nhưng **giữ visibility PUBLIC hiện tại theo xác nhận của người dùng**. Không dựng registry Dreamy, không đưa Dreamy lên OpenUPM, không đổi license. Landscape, player build và test thiết bị nằm ngoài đợt này.

## Kết quả mới nhất — GitHub + preset

**Cập nhật 2026-12-04:** theo yêu cầu push thẳng, code đã lên `main` của template và 20 repo package. Không tạo thêm PR, force-push, thay tag, visibility hoặc license. Giữ commit upstream mới của Debugger khi hợp nhất quickstart; không push ButtonFeedback WIP hoặc ProjectSettings của Editor. [Bằng chứng direct push](evidence/ai-ready/direct-push.json).

- Ba preset Foundation/UI/Economy resolve và compile trên consumer riêng, không có dependency `file:` hoặc dùng Assets/sandbox của template. Economy import Settings/Shop sample compile pass; cập nhật bốn commit vá remote và chạy New Input System only: **9/9 input/presenter tests pass**.
- Thêm helper [apply-package-preset.py](../Tools/apply-package-preset.py): mặc định preview, merge giữ dữ liệu khác, conflict cần replace theo package, chặn embedded shadow/Editor đang mở/registry Dreamy cũ; không sửa lock hoặc gọi network. **7 regression pass** và được thêm vào CI. [Snapshot pin](packages/preset-sources.json) dùng cho closure checks, tách khỏi catalog discovery revision khác.
- Rà helper bổ sung trường hợp embedded có tên thư mục tùy ý: lấy identity từ `package.json` thay vì suy từ tên folder, regression vẫn 7/7. Clone Git sạch tại `01ee122` chạy từ cwd khác pass ba lệnh docs/skill/merge và checkout giữ sạch; ba kiểm tra âm (thiếu dependency Git, pin branch động, hash lệch snapshot) đều bị chặn và không ghi file ngoài mutation thử nghiệm đã rollback.
- **20 repo package đã push main**, có commit receipt và ancestry giữ nguyên các commit đã kiểm tra. Preset pin bốn bản vá DataConfig 1.0.2, UI 1.2.1, Settings/Shop 0.3.1. [Ledger commit/artifact](packages/release-preparation.json). Không tạo/thay tag; cài bằng hash không cần chờ tag. Các PR trước đó là lịch sử.
- Codex native HTTP config parse và C#/RQL đọc đúng project/scene/Console pass. Claude CLI đọc đúng project config nhưng báo **Pending approval**; cần người dùng duyệt MCP trong Claude Code. Không chạy thêm model, không bypass trust hoặc sửa global config.
- Năm lỗi Debugger lịch sử đều pass trong lượt clone mới; broad suite **96/97**, một pixel assertion khác fail. Test đó riêng **1/1**, cả fixture screenshot **24/24** pass. Chưa xác định nguyên nhân flake, không sửa runtime theo suy đoán hoặc công bố full suite xanh.

Bằng chứng mới: [git-distribution.json](evidence/ai-ready/git-distribution.json). Receipt cũ bên dưới giữ scope/revision lịch sử; không dùng để khẳng định các phần chưa kiểm.

Template đã có hosted [CI pass tại `e91e703`](https://github.com/Dreamy-Game-Foundation/dreamy-template-project/actions/runs/47091844116): docs/config, skill copy và bảy merge regressions, bao gồm follow-up nhận diện embedded theo package ID. Code hiện đã push main theo yêu cầu mới; receipt CI/runtime cũ vẫn giữ đúng scope/revision. Không đánh dấu full runtime/native-client acceptance từ CI docs.

## Đã làm

- Thêm AGENTS/CLAUDE ngắn, convention MVP/DI/SOLID/UniTask/EventBus/data ownership và quy trình tìm package organization trước khi viết feature mới.
- Tách README thành các trang theo chủ đề; README từ 42.235 byte xuống 2.645 byte (44 dòng). Chưa đo token hoặc benchmark hành vi phiên AI mới.
- Sau rút gọn: 12 skill mặc định và 4 agent; 31 hướng dẫn chuyên biệt chuyển thành tài liệu ngoài discovery. Luật gom vào coding convention, lifecycle/async và verification. Nguồn trong `.agents`/`.codex`, adapter Claude trong `.claude`; compatibility snapshot giữ provenance và phải đối chiếu source hiện tại. Không tự spawn specialist. Xem [kết quả rút gọn](agents/compact-guidance.md).
- Có script đồng bộ skill giữa hai client; không copy toàn bộ toolkit. `.dreamy-codex`, `Tools/dreamy-kit` và wrapper toolkit không có trong kết quả cuối.
- Catalog 21 package từ sandbox, bao gồm daily reward, missions, tutorial, localization; ghi source commit/fingerprint và trạng thái chưa xác minh tương thích. README package nguồn có bản đồ API 3–5 thao tác khi source đủ, asmdef và dependency; không bịa API chỉ để đủ số lượng.
- Có ba manifest fragment Git pin cho foundation/UI/economy; bổ sung Physics2D mà DOTween cần, được phát hiện qua consumer tối thiểu. Có helper merge và hướng dẫn auth SSH/HTTPS/CI, conflict, rollback; Git là phương án phân phối đã chốt.
- Bản vá package được sửa trước trong `dreamy-package-sandbox/LocalPackages`, sau đó đồng bộ đúng phần liên quan: DataConfig 1.0.2 local khai UniTask; Settings/Shop 0.3.1 local khai Economy/Feedback; UI có Input System dependency, asmdef và Esc phân nhánh input mode, null-check keyboard. Giữ công việc button feedback dở của sandbox.
- Template vendored DataConfig patch để không phụ thuộc release chưa tồn tại; UI template giữ 1.1.0 + patch, không copy toàn bộ UI 1.2.0 đang dirty trong sandbox. Không đổi runtime API ngoài phần input đã nêu.
- UniTask/DOTween pin hash đã resolved, giữ nguyên nguồn DOTween hiện tại. Chưa quyết định license/nguồn phân phối mới.
- Dọn 8 backup config và `.meta`; bỏ tracked IDE state, giữ cấu hình VS Code dùng chung trong `docs/ide/vscode` và thêm ignore.
- Sample nhập vào `_Feature` đổi tên theo Shop/Settings/Economy/Feedback, giữ GUID và cập nhật code/test paths. README ghi version import lịch sử và owner tùy biến. 136/138 GUID được giữ; hai GUID bỏ đi thuộc thư mục bọc rỗng và không có asset tham chiếu.
- MCP pin 2.0.1, UPM resolve/compile được; thêm `.mcp.json` Claude. Bỏ entry Codex cũ thiếu cả URL/command gây rủi ro `invalid transport`; config hiện tại được Codex CLI 0.172.0 đọc thành công trong môi trường tách khỏi global config.
- Hướng dẫn phân phối đã chuyển sang GitHub + preset; không còn chờ hạ tầng registry. Hướng dẫn landscape cũ giữ để tham khảo, chưa làm prefab/device matrix.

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

## Phần còn thao tác native / chưa chứng minh

Package và verification Editor đã được tiếp tục theo yêu cầu mới. Quyết định phân phối và visibility hiện hành ghi ở đầu báo cáo; không áp dụng việc hoãn package của lượt trước cho công việc mới.

- **Source distribution đã xong:** 20 package và template đã push main, giữ Git hash của các bản vá đã kiểm; không còn chờ PR/merge. Không có runtime ButtonFeedback WIP trong commit UI được push. Tạo tag là bước phát hành tùy chọn sau này, không phải điều kiện cài preset hiện tại.
- **Claude MCP:** native client báo Pending approval; cần mở Claude Code tại project để duyệt rồi kiểm kết nối. Codex C#/RQL đã chạy từ phiên hiện tại; chưa có benchmark hành vi model độc lập.
- **Debugger:** broad suite 96/97 còn một screenshot pixel flake chưa rõ nguyên nhân, dù test/fixture chạy riêng pass. Đây là giới hạn verification, không tự kết luận lỗi runtime hoặc xóa receipt fail.
- **Private auth:** repo hiện public theo lựa chọn người dùng. Hướng dẫn/SSH transform đã có, nhưng chưa chứng minh resolve trên repo private thật; public access pass không thay acceptance private auth.
- **DOTween:** giữ nguyên nguồn/hash/license, không publish lại. Chỉ cần quyết định riêng của lead nếu sau này đổi vendor/phân phối lại.
- **Platform/UI:** không chạy Android Back thiết bị, player build hoặc landscape visual matrix theo phạm vi đã loại trừ. Legacy-only compile và New-only input đã có bằng chứng tương ứng.

## Tiếp tục

1. Phần template: chạy `python3 Tools/check-ai-docs.py`, `python3 Tools/sync-ai-skills.py --check` và `python3 -B -m unittest discover -s Tools/tests -p 'test_*.py'`. GitHub workflow chạy cùng lệnh; hosted run ghi riêng khi có receipt.
2. Dùng [ba ví dụ tra cứu](agents/task-examples.md) để thêm panel/config-save/feature theo package-first. Đây là walkthrough từ source, không phải kết quả phiên model độc lập.
3. Duyệt project MCP trong Claude Code bằng giao diện native rồi kiểm identity/scene/Console trước mutation; không tự gọi model nền hoặc sửa trust global.
4. Dùng main và preset đã pin hash; PR không còn là gate theo yêu cầu mới. Khi cần phát hành tag sau này, giữ nguyên source đã kiểm và không ghi đè tag cũ. Registry Dreamy không còn là bước tiếp theo của plan.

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
