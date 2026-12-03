# Plan: Dreamy template thuận tiện cho AI và tái sử dụng package

Ngày lập: 2026-12-03. Baseline template: `90c959b`. Trạng thái: **đang triển khai**. Điều chỉnh theo yêu cầu: chỉ tích hợp agent/skill/rule Unity-C#, không đưa runtime CLI, harness hoặc hooks vào template. Tiến độ tại [báo cáo triển khai](../ai-ready-implementation.md).

## Trạng thái sau đợt commit và kiểm tra tiếp

**Điều chỉnh phạm vi mới:** người dùng yêu cầu để các thay đổi package làm sau. Giữ các commit/bản vá đã có; không sửa tiếp package, không chẩn đoán/sửa Debugger, không tag/push/publish hoặc chuyển dependency registry trong nhánh công việc hiện tại. Tiếp tục tài liệu, cấu hình và kiểm tra chỉ thuộc template.

| Phần việc | Trạng thái |
| --- | --- |
| Baseline, tài liệu, convention và package-first | Đã commit; bộ 12 skill/4 agent đã kiểm cấu trúc/config |
| Quickstart/catalog và dependency/input patch | Đã commit local tại 20 repo package; consumer tarball compile pass |
| Presenter lifecycle regression | Chuyển đúng test layer; 319/319 EditMode pass, sáu presenter PlayMode pass |
| PlayMode rộng với graphics | 131/136; năm lỗi Debugger 0.1.7 còn mở, chưa toàn-suite acceptance |
| MCP 2.0.1 | Protocol live/RQL/C# pass; chưa mở phiên model native của hai client |
| Scoped registry / remote package release | Chờ endpoint/auth/review; chưa tag/push/publish |
| Landscape | Hướng dẫn đã có; prefab variant và device visual matrix chưa yêu cầu triển khai |
| Kiểm tra docs/config trong CI | Đã thêm script chỉ đọc và GitHub workflow; kiểm local pass, hosted CI chưa chạy |
| Ví dụ luồng sử dụng | Đã có panel, config/save, Daily Reward và capability chưa biết; source walkthrough, chưa phải benchmark model |
| Clone/máy mới | Clone Git sạch tại 9bf0c32 chạy docs/config checks pass, native Codex config parse độc lập; hướng dẫn onboarding đã sửa drift. Không phải Unity/client-model acceptance |
| Unity first-open | Phát hiện marker MCP ready được commit trong khi NuGet DLL bị ignore; chỉ sửa baseline ProjectSettings và thêm check. Clone candidate 34/34 EditMode + 12/12 PlayMode liên quan pass; bằng chứng ở clean-unity-consumer.json, package vẫn hoãn |

Commit/artifact ledger và các giới hạn tại [báo cáo](../ai-ready-implementation.md), [release preparation](../packages/release-preparation.json).

## 1. Mục tiêu và giới hạn

Giúp Claude/Codex tìm đúng luật, package, API và điểm tích hợp với ít tài liệu phải đọc; game mới mượn package không phụ thuộc ngầm vào template.

Giữ kiến trúc hiện tại. Chuẩn hóa cách sử dụng `GameInstaller`, MVP, DI qua composition root, UniTask, EventBus và dữ liệu theo owner. Không thay DI framework, viết lại foundation hoặc tự xây thêm shop/save/tutorial chỉ để minh họa convention.

Ưu tiên triển khai: **tài liệu + convention + package discovery → dependency/input → registry → MCP → responsive**. Registry là hạng mục chính của kế hoạch vì tổ chức dự kiến xây scoped registry; manifest Git là giải pháp dùng ngay trong lúc chờ.

## 2. Kết quả khảo sát

| Hạng mục | Bằng chứng / kết luận hiện tại |
| --- | --- |
| Unity | `ProjectSettings/ProjectVersion.txt`: `6000.4.12f1`. |
| Tài liệu | `README.md`: 42.235 byte; chưa có `AGENTS.md`/`CLAUDE.md` tại root trong checkout. Có hướng dẫn AGENTS được cung cấp trong phiên làm việc. |
| Workflow | `docs/agents/dreamy-workflow.md` mà hướng dẫn tham chiếu chưa có. Có `.dreamy` chứa checkpoint/evidence cũ; không xem đó là nghiệm thu cho kế hoạch mới. |
| Toolkit | Source cục bộ: `/run/media/tutrinh/NewData/dreamy-codex-toolkit`, version `0.1.0-alpha.4`, commit khảo sát `286fc2d`; có preset `dreamy-template`, rules và compatibility catalog. |
| Compatibility | Catalog toolkit và template có commit/version khác nhau, ví dụ Core/DataConfig/UI. Phải đối chiếu lại trước khi đưa ra API quickstart đã xác minh. |
| Kiến trúc | `Assets/_Project/Scripts/Bootstrap/README.md` đã mô tả composition root, MVP, presenter lifecycle và cleanup. Đây là nguồn tốt để chuẩn hóa, tránh tạo convention trái với code. |
| Input | UI `PanelManager.Update()` gọi `Input.GetKeyDown`; runtime asmdef chưa tham chiếu `Unity.InputSystem`. Template đang đặt `activeInputHandler: 2` (Both), nên cấu hình hiện tại có thể che lỗi khi game khác dùng New only. |
| Dependency | DataConfig cache hiện tại dùng UniTask nhưng `package.json` không khai báo. Sample Settings tham chiếu Economy; sample Shop tham chiếu Feedback. Cần phân biệt dependency runtime và dependency sample. |
| Package source | UI và một số feature đang embedded; package nền tảng dùng Git. Không sửa `Library/PackageCache` để phát hành bản vá. |
| Version | Settings/Shop embedded đều `0.3.0`, nhưng thư mục sample nhập vào `_Feature` còn `0.2.2`/`0.1.2`. Tên thư mục không đủ kết luận code bên trong cũ; cần diff trước khi di chuyển hoặc cập nhật. |
| Dọn repo | Có 8 backup DataConfig và `.meta` tương ứng; `.idea`/`.vscode` có file được Git theo dõi. |
| MCP | Manifest/lock ghi `com.ivanmurzak.unity.mcp` `1.17.0`; `.codex/config.toml` có endpoint HTTP cục bộ, chưa có `.mcp.json`. |
| Third party | Manifest UniTask và DOTween chưa pin revision; lock đã lưu hash. DOTween lấy từ mirror `grashaar/DOTween`. |

Đã recall lessons theo scope lập kế hoạch; không có kết quả phù hợp. Chưa chạy Unity compile, PlayMode, build hoặc xác minh MCP trực tiếp trong công việc lập plan này.

## 3. Giai đoạn 0 — Chốt baseline và quyền sở hữu

**Ước lượng: 0,5 ngày.**

- Ghi project profile: Unity, input, render pipeline đang active, manifest/lock, asmdef, scene khởi động và test hiện có.
- Đối chiếu phiên bản khai báo, phiên bản `package.json`, commit resolved và compatibility record. Phân biệt dependency version cũ với lỗi không tương thích đã chứng minh.
- Chốt revision toolkit dùng cho đợt tích hợp; xem trước nội dung cài bằng `--dry-run`. Kiểm tra hỗ trợ Claude thực tế; chưa có adapter thì lập patch upstream, không coi file cấu hình là bằng chứng hoạt động.
- Xác định repo nguồn của từng package embedded và quy trình đồng bộ về template. Bản vá reusable phải có upstream owner/release; tránh duy trì hai bản package khác nhau vô thời hạn.
- Tạo checkpoint cho công việc triển khai kéo dài nhiều phiên, ghi phạm vi, bước kế tiếp và bằng chứng mới. Không đổi checkpoint công việc cũ thành checkpoint của kế hoạch này.

**Nghiệm thu:** có baseline và danh sách drift/unknown; mọi thay đổi package có repo nguồn và người phụ trách. Nếu thiếu quyền repo nguồn, vẫn làm được phần template và chuẩn bị patch rõ ràng, nhưng chưa đánh dấu package đã phát hành.

## 4. Giai đoạn 1 — Điểm vào ngắn và tài liệu đọc theo nhu cầu

**Ước lượng: 1–1,5 ngày. Giải quyết #1, #2 và một phần #6.**

Đầu ra dự kiến:

```text
AGENTS.md                         # luật chung, khoảng một trang
CLAUDE.md                         # điểm vào Claude, dẫn đến cùng bộ luật
README.md                         # giới thiệu, chạy nhanh, mục lục
docs/agents/dreamy-workflow.md
docs/agents/coding-conventions.md
docs/agents/package-first.md
docs/agents/task-routing.md
docs/bootstrap.md
docs/ui.md
docs/config-save-economy.md
docs/addressables.md
docs/async-lifecycle.md
docs/audio-feedback-pooling.md
docs/build-and-verification.md
docs/packages/quickstart.md
docs/packages/catalog.json
docs/packages/manifest-presets/
```

Chọn `docs/` thống nhất để khớp đường dẫn workflow; không tạo thêm cây `Docs/` trùng chủ đề trên Linux.

AGENTS nêu: bản đồ owner, đường dẫn mẫu chuẩn, quy trình thêm màn/service/config, ưu tiên package Dreamy, ranh giới Runtime/Editor, GUID/serialization, lifecycle và yêu cầu verification. CLAUDE dẫn tới nguồn luật chung bằng cơ chế đã kiểm tra với Claude; tránh chép hai bộ convention độc lập.

Tách README theo chủ đề, giữ liên kết tương đối và cập nhật liên kết từ các README con. Mẫu chuẩn trỏ tới `GameInstaller`, Home MVP và feature installer thật; không nhân bản ví dụ dài dễ lỗi thời.

**Nghiệm thu:** README mục tiêu tối đa khoảng 150 dòng; phần hướng dẫn mặc định AI phải đọc mục tiêu tối đa khoảng 2.000 token đo thực tế nếu có công cụ. Chưa đo token thì báo byte/dòng. Một tác vụ thêm panel chỉ cần điểm vào + tài liệu UI/owner liên quan, không cần đọc toàn bộ README. Không có link nội bộ hỏng.

## 5. Giai đoạn 2 — Toolkit, skill và coding convention

**Ước lượng: 1,5–2 ngày. Làm ngay sau giai đoạn 1.**

### 5.1. Cách tích hợp toolkit

- Chọn agent/skill/rule Unity-C# từ revision toolkit đã chốt; lưu bản portable trong project. Không kèm CLI runtime, wrapper toolkit hoặc harness.
- Ghi provenance/revision bộ đã chọn trong `.agents/toolkit-source.json`; cập nhật có chọn lọc và đồng bộ adapter Claude. Không copy toàn bộ toolkit.
- Chỉ 12 skill cốt lõi và 4 agent được đăng ký mặc định; 31 guide chuyên biệt chuyển vào docs ngoài discovery. Luật gom thành ba trang convention; xem [bộ rút gọn](../agents/task-routing.md).
- Cùng một bộ luật nguồn cho Codex và Claude; ánh xạ entrypoint/skill discovery theo từng client và thử bằng phiên mới.
- Không cài hooks, transcript collection, model chạy nền hoặc tự động promotion skill.
- Bổ sung `.editorconfig` theo style đang dùng, chỉ áp dụng dần cho code thay đổi; không format hàng loạt repo.

### 5.2. Bộ skill sau rút gọn

Mặc định: `unity-project-analysis`, `dreamy-architecture`, `dreamy-template`, `dreamy-core`, `dreamy-feature`, `dreamy-dataconfig`, `dreamy-datasave`, `dreamy-ui`, `unity-async`, `dreamy-assets`, `unity-testing`, `production-code-review`.

Agent mặc định: `dreamy_plan`, `dreamy_unity_developer`, `dreamy_tester`, `dreamy_code_reviewer`. Chỉ delegate theo yêu cầu người dùng.

Các hướng dẫn audio/feedback/localization, daily/shop/settings/tutorial/progression, responsive, physics/input, animation/camera, profiling/VFX/editor/package maintenance được tra theo [mục lục tùy chọn](../agents/optional-skills/README.md), không đăng ký skill mặc định. Tên guide không chứng minh package đã cài hoặc API đã được xác minh.

### 5.3. Convention bắt buộc khi viết code mới

| Chủ đề | Quy tắc áp dụng |
| --- | --- |
| Composition root / DI | Giữ `GameInstaller` và feature root hiện có. Đăng ký/resolve tại owner cấp cao, truyền dependency xuống bằng constructor/Initialize/factory. Không thêm DI container chỉ để đạt phong cách DI. |
| MVP | View nhận input và render; Presenter điều phối; Service/Model giữ quy tắc. View không tự sửa wallet/save. Tái sử dụng presenter factory và lifecycle hiện có. |
| SOLID | Một owner rõ cho từng trách nhiệm; interface tại ranh giới cần thay thế/test. Không tạo repository/factory/event cho mọi class một cách máy móc. |
| UniTask | Async có owner, cancellation, xử lý lỗi và chống thao tác lặp. Panel đóng/cache phải hủy tác vụ theo lần mở; chỉ dùng token OnDestroy là chưa đủ. Fire-and-forget có chủ đích và đường báo lỗi. |
| EventBus | Dùng contract đã xác minh; subscribe/unsubscribe theo owner. Gọi trực tiếp cho command cần kết quả; bus cho notification phù hợp. Không biến bus thành nơi giấu dependency hoặc cấp thưởng nhiều lần. |
| Data-driven | Config tĩnh → DataConfig/JSON khi phù hợp; persistent player state → Datasave; runtime state tách riêng. Có stable ID, validation, schema/migration khi cần. ScriptableObject vẫn hợp lệ với authored asset phù hợp. |
| Economy/feature | Wallet/reward/shop theo owner package hiện có. UI không tự trừ tiền/cấp item; thao tác cần transaction/idempotency dùng contract đã kiểm chứng. |
| Package boundary | Project giữ luật game và glue; package giữ capability reusable. Runtime không tham chiếu Editor; package không phụ thuộc code project. |
| Unity/assets | Giữ GUID, serialized field/reference và prefab override. Handle, pool, event, tween phải có cleanup owner. |
| Code style | Theo namespace/naming/assembly sẵn có; file nhỏ theo trách nhiệm, tránh manager chứa mọi thứ. Không thêm abstraction hoặc tối ưu khi chưa có nhu cầu/bằng chứng. |

**Nghiệm thu:** hai client ở phiên mới tìm được cùng convention; thử trên clone sạch không có global toolkit. Chứng minh workflow inspect/sửa/Unity compile/test trực tiếp, không cần runtime toolkit. Review một tác vụ panel/service/config dựa trên convention và các mẫu hiện có.

## 6. Giai đoạn 3 — Ưu tiên package Dreamy và API quickstart

**Ước lượng: 1,5–2 ngày. Giải quyết #3 và chuẩn bị registry.**

### 6.1. Quy trình trước khi triển khai feature

1. Tìm owner trong template và package đã cài.
2. Tra catalog Dreamy: capability → package → phiên bản → tài liệu/API → dependency → sample → verification.
3. Nếu chưa có cục bộ, tra registry và repo trong organization `Dreamy-Game-Foundation`; giai đoạn chưa có registry dùng catalog nguồn đã ghi provenance. Registry search cần metadata capability/keyword, không chỉ tìm theo tên.
4. Kiểm tra Unity/version, Runtime/Editor asmdef, dependency, compatibility commit và license hiện hành.
5. Nếu phù hợp: dùng package và viết glue nhỏ ở project. Nếu thiếu phần mở rộng: dùng extension point hoặc chuẩn bị bản vá upstream.
6. Chỉ viết mới khi chưa có capability phù hợp hoặc có ràng buộc được chứng minh. Ghi ngắn đã tìm ở đâu, thiếu gì và owner của phần mới; không yêu cầu xin phép lặp lại cho các quyết định triển khai thông thường đã được giao.

Nếu registry/mạng không truy cập được, dùng catalog/lock đã pin trong giới hạn bằng chứng, ghi `unknown` cho phần chưa kiểm tra; không diễn giải lỗi kết nối thành “organization chưa có package”.

Catalog bao phủ save, JSON config, shop, daily reward, mission/quest, tutorial, localization, settings, economy, UI, audio, feedback, assets. Với capability chưa khảo sát: ghi `unknown`; chỉ ghi `absent` sau khi tìm đủ nguồn phù hợp. Không tạo sẵn tên `com.dreamy.*` cho package chưa xác nhận.

Schema tối thiểu: package ID, capability, repo/registry, version + commit, Unity, asmdef, dependency runtime/sample, quickstart path, verification status/date và owner. Tái sử dụng compatibility catalog của toolkit; catalog project chỉ thêm routing/capability và đối chiếu baseline, không duy trì hai nguồn sự thật API độc lập.

### 6.2. Quickstart mỗi package

Mỗi README package có: mục đích; 3–5 thao tác API có thật; asmdef cần tham chiếu; dependency; đoạn tích hợp root ngắn; lifecycle/cleanup; sample và test. Tách dependency bắt buộc, integration tùy chọn và sample. Quickstart được kiểm tra ở repo nguồn package và minimal consumer; không chỉ chạy trong template đầy đủ dependency.

Xuất manifest mẫu cho ba bộ: foundation, UI, economy/features. Git URL pin đủ dependency trong thời gian chưa có registry. Khi registry sẵn sàng, sinh biến thể semver từ cùng catalog và kiểm tra không có placeholder trong bản copy-paste chính thức.

**Nghiệm thu:** tác vụ “thêm daily/mission/localization” luôn có kết quả discovery trước thiết kế; không mặc định viết lại. Các đoạn quickstart compile với đúng package/version được ghi; package không có trong baseline không được ghi là đã hỗ trợ runtime.

## 7. Giai đoạn 4 — Sửa dependency, input và vệ sinh repo

**Ước lượng: 1,5–2,5 ngày. Giải quyết #4, #5, #7, #8.**

- **Input:** sửa ở nguồn package UI, phát hành patch rồi cập nhật template. Ưu tiên Input System khi `ENABLE_INPUT_SYSTEM`, có null-check keyboard; fallback legacy chỉ khi `ENABLE_LEGACY_INPUT_MANAGER`. Bổ sung tham chiếu asmdef/khai báo dependency phù hợp. Nếu muốn package hoạt động khi không cài Input System, cần tách adapter assembly tùy chọn; chỉ thêm `#if` chưa giải quyết mọi dependency asmdef.
- Kiểm tra New only, Legacy only, Both và trường hợp không có keyboard theo ma trận hỗ trợ đã chọn. Mỗi lần nhấn Esc/Back chỉ xử lý một lần, giữ thứ tự popup/panel và kiểm tra Android Back thực tế.
- **DataConfig:** thêm UniTask dependency tại repo nguồn; đối chiếu semver thực tế, test package riêng, release patch và cập nhật manifest/lock template bằng UPM.
- **Settings/Shop:** runtime dependency khai báo bắt buộc trong `package.json`. Với dependency chỉ dùng trong sample: chọn có chủ đích giữa khai dependency cho toàn package, tách integration package hoặc sửa sample để bỏ coupling; ghi quyết định và bảo đảm đường import sample mặc định compile. README cảnh báo một mình chưa đủ nếu sample mặc định chắc chắn compile lỗi.
- **Backup/IDE:** kiểm tra reference trước khi bỏ backup và `.meta` tương ứng. Bỏ file IDE cá nhân khỏi Git, thêm ignore `*.bak`, `*.bak-*` và `.meta` tương ứng. Giữ hoặc chuyển cấu hình IDE dùng chung có chủ đích thành example trước khi ignore cả thư mục.
- **Sample:** diff bản nhập với `Samples~` và đánh dấu phần project đã tùy biến; đặt đường dẫn theo feature, bỏ version khỏi thư mục project. Lưu provenance version/commit + tùy biến trong tài liệu hoặc metadata. Di chuyển qua Unity/giữ `.meta`; tìm string path và Addressables bị ảnh hưởng. Không reimport ghi đè tùy biến để làm tên thư mục khớp version.

**Nghiệm thu:** compile/test liên quan ở package nguồn và minimal consumer; import Settings/Shop sample không thiếu assembly. Template bootstrap và panel smoke pass. Không mất GUID, missing script, serialized reference hoặc tùy biến sample. Static check không thay thế PlayMode/input check.

## 8. Giai đoạn 5 — Scoped registry Dreamy và pin dependency

**Ước lượng: 2–3 ngày sau khi có hạ tầng/quyền publish. Giải quyết #6, #12.**

- Chốt owner vận hành, endpoint, authentication, nơi lưu package và quy trình backup. Chọn registry tương thích UPM sau một spike; có thể dùng Verdaccio nếu đáp ứng nhu cầu vận hành.
- Scope `com.dreamy` trỏ registry tổ chức; giữ OpenUPM cho scope hiện tại. Không thêm scope rộng để chặn nhầm package Unity/third party.
- Publish theo thứ tự dependency graph và phiên bản metadata đã đối chiếu. Một version là immutable; CI kiểm manifest, asmdef, dependency closure, test phù hợp, nội dung artifact và minimal consumer trước publish.
- Xử lý dependency ngoài Dreamy: registry Dreamy không tự cung cấp UniTask/DOTween chỉ vì đã khai trong package.json. Chọn nguồn phân phối và pin hợp lệ cho cả dependency này; không đổi tên/mirror tùy tiện.
- Chuyển template sang registry bằng PR riêng sau khi clean consumer resolve thành công. Package embedded có chủ đích để phát triển được tài liệu hóa; bản template tiêu thụ registry không giữ embedded copy vô tình che bản đã publish.
- Không commit credential; cung cấp hướng dẫn auth cho máy dev/CI. Lưu manifest/lock baseline để rollback và thử cả clone sạch, cache trống, auth thiếu và registry không sẵn sàng.
- UniTask/DOTween: đánh giá pin tại hash đang resolved trước để tách reproducibility khỏi nâng cấp. Đổi nguồn DOTween là quyết định riêng sau khi lead xác nhận nguồn/license/khả năng redistribute; không khẳng định mirror vi phạm chỉ từ URL.

**Nghiệm thu:** project ngoài template chỉ thêm registry + các package trực tiếp của bộ đã chọn và resolve đủ dependency. Không dựa vào `Library` của template. Có publish receipt/version, hướng rollback và đường Git pin dùng trong giai đoạn chuyển tiếp.

## 9. Giai đoạn 6 — Claude MCP và đánh giá nâng Unity MCP

**Ước lượng: 0,5–1,5 ngày. Giải quyết #9.**

Tách làm hai thay đổi: thêm `.mcp.json` Claude cho phiên bản đã biết hoạt động; sau đó đánh giá nâng MCP. Kiểm tra plugin/server/client và schema cấu hình cùng nhau, dùng endpoint local đã xác minh, tránh chép đường dẫn riêng của máy.

Đọc release/migration của version đích và pin bản cụ thể. Kiểm tra tool discovery thực tế: RQL, C# execution có thể thay đổi tên, extension, visibility hoặc điều kiện license theo phiên bản; không coi “2.x” là bằng chứng đủ công cụ.

Nghiệm thu từ phiên Codex và Claude mới: kết nối đúng project, đọc scene/Console, kiểm tra compile và chạy một test phù hợp; thử RQL/C# execution vô hại nếu có. Nếu thêm thử mutation thì dùng scene tạm và dọn sau kiểm tra. Giữ rollback package/lock/client config tương ứng. Không gọi MCP hoạt động chỉ vì đã ghi file config.

## 10. Giai đoạn 7 — Hướng dẫn landscape và kiểm tra UI

**Ước lượng: 0,5 ngày tài liệu; thêm 1–2 ngày nếu làm prefab/layout. Giải quyết #14.**

Bản đầu ghi rõ orientation, CanvasScaler, anchor/safe area, camera và các sample bị ảnh hưởng khi đổi màn ngang. Sau đó chỉ làm landscape prefab variant nếu cần dùng ngay; tránh nhân đôi toàn bộ UI mặc định.

**Nghiệm thu:** hướng dẫn đổi portrait → landscape có thể làm theo; nếu có thay đổi prefab phải có screenshot thật và kiểm tra Settings/Shop/holder liên quan ở portrait 9:16, landscape 16:9, điện thoại dài và tablet. Không mất binding/event/presenter; kiểm tra notch/safe area và nội dung dài.

## 11. Chia PR, phụ thuộc và nguồn sửa

| PR | Nội dung | Phụ thuộc | Nơi sửa chính |
| --- | --- | --- | --- |
| 1 | Baseline, AGENTS/CLAUDE, tách docs | Giai đoạn 0 | Template |
| 2 | Agent/skill/rule được chọn, convention, adapter client | PR 1 | Toolkit + template |
| 3 | Catalog package-first, quickstart, manifest Git presets | PR 1–2, xác minh API | Toolkit + các repo package + template |
| 4 | Input/dependency patch và đồng bộ release | Baseline; bổ sung catalog sau release | Repo package + template |
| 5 | Backup/IDE cleanup, sample path/provenance | Baseline; sample phải đối chiếu nguồn | Template |
| 6 | Registry pipeline + migration template + dependency pin | PR 3–4, hạ tầng, quyết định nguồn/license liên quan | Registry infra + repo package + template |
| 7 | Claude MCP; upgrade MCP thành commit/PR tách biệt | PR 1; version/tool spike | Template, toolkit adapter nếu cần |
| 8 | Landscape guide; prefab variant tùy nhu cầu | Tài liệu UI; stable sample paths | Template + package sample khi phù hợp |

Ước lượng tổng khoảng **9–15 ngày công** cho một người, chưa tính thời gian chờ hạ tầng/review và landscape prefab tùy chọn. Đây là dự trù để chia việc; điều chỉnh sau giai đoạn 0, số lượng package cần quickstart và kết quả spike registry/MCP.

## 12. Điều kiện hoàn thành toàn bộ

Phần package/remote registry/Debugger dưới đây được hoãn theo điều chỉnh phạm vi ở đầu plan. Template có thể nghiệm thu riêng tài liệu/config; không dùng kết quả đó để đánh dấu phần package/device/client chưa chạy là hoàn thành.

- Clone sạch có hướng dẫn chung, agent/skill/rule theo toolkit revision cố định và docs liên kết đúng; không đòi công cụ chỉ tồn tại trên máy tác giả.
- Claude và Codex đều tìm được owner/convention/package qua phiên mới; tác vụ không liên quan không phải đọc toàn bộ bộ skill.
- Thử ba tình huống: thêm panel; thêm config + save; tích hợp một feature organization đã xác nhận tồn tại. Kết quả có package discovery, dependency/owner, thay đổi tối thiểu và kiểm tra tương ứng. Thêm tình huống package chưa biết để chứng minh AI báo giới hạn thay vì bịa API.
- Đo số tài liệu/byte phải đọc trước và sau trên cùng tác vụ; không công bố giảm token khi chưa đo.
- CI chạy static docs/catalog/package checks; Unity compile/EditMode/PlayMode chỉ ở phạm vi thay đổi cần chứng minh. Không chạy batchmode trên project đang mở trong Editor.
- Mỗi PR báo `pass`, `fail`, `degraded` hoặc `not-run` với bằng chứng mới đúng revision/phạm vi. Không dùng receipt cũ để xác nhận runtime mới.
- Package-source fixes đã có release hoặc được ghi rõ đang chờ upstream; registry consumer resolve được đủ dependency từ môi trường sạch.
- Lead xác nhận phương án nguồn/license DOTween trước bước đổi nguồn/phân phối có liên quan; endpoint/quyền registry được chốt trước migration. Các quyết định này không cản việc làm tài liệu và convention trước.

## Nguồn kỹ thuật tham chiếu

- [Unity: Scoped registries](https://docs.unity.com/en-us/engine/6000.0/manual/packages-list/upm-scoped): phân phối package nội bộ theo scope.
- [Unity: Git dependencies](https://docs.unity.com/en-us/engine/6000.0/manual/packages-list/upm-git): Git dependency khai ở project manifest; UPM không hỗ trợ Git dependency giữa các package trong package.json.
- [Unity MCP upstream](https://github.com/IvanMurzak/Unity-MCP): đối chiếu version/plugin/server/client và công cụ thực tế trước nâng cấp.
- Toolkit cục bộ tại revision khảo sát: `templates/dreamy-workflow.md`, `presets/dreamy-template.json`, `rules/index.json`, `compatibility/dreamy-packages.json`. Đây là nguồn khảo sát, không phải đường dẫn máy tác giả để đưa vào template phát hành.
