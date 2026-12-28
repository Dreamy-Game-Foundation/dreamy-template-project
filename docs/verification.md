# Kiểm tra và xử lý lỗi

## Hai workflow độc lập

- [AI documentation](../.github/workflows/ai-docs.yml) chỉ chạy thủ công tại **Actions → AI documentation → Run workflow**. Push và pull request không kích hoạt workflow này.
- [Unity validation](../.github/workflows/unity-validation.yml) chạy trên pull request, push vào `main` khi thay đổi Assets, Packages, ProjectSettings hoặc chính workflow và hai script Unity. Có thể chạy thủ công. Job `project` trên Ubuntu kiểm manifest, lock, pin Dreamy, GUID trong Git và scene build bằng `python3 Tools/check-unity.py`. Job này không kiểm cấu hình AI hay yêu cầu Unity.
- Job `tests` chỉ chạy trên push vào `main` hoặc khi chọn chạy thủ công trên `main`, sau khi job `project` đạt và biến Actions `UNITY_TESTS_ENABLED` bằng `true`. Khi chưa bật, GitHub hiển thị Skipped. Kết quả xanh của riêng job `project` chưa chứng minh Unity compile được.

### Runner cho EditMode và PlayMode

Dùng runner Linux riêng với nhãn `self-hosted`, `linux`, `unity`, Python 3.11+, màn hình hoặc Xvfb, Unity đúng [phiên bản](../ProjectSettings/ProjectVersion.txt) đã kích hoạt license và quyền đọc các repo UPM, NuGet. Runner dùng đường dẫn Unity Hub mặc định trong home hoặc biến môi trường `UNITY_EDITOR_PATH` trỏ đến executable. Dùng vùng save riêng cho CI.

Chạy `bash Tools/run-unity-tests.sh` trong checkout sạch khi Editor chưa mở project. Lần chạy EditMode bỏ các biến nhận diện CI cho riêng tiến trình Unity để MCP 2.3.0 tự restore DLL. PlayMode tắt MCP sau đó. Script kiểm XML của từng assembly và in đường dẫn log. Workflow cũng kiểm tra manifest và lock sau khi Unity resolve. Khi runner đã sẵn sàng, đặt biến ở **Settings → Secrets and variables → Actions → Variables**.

## Chọn bằng chứng theo thay đổi

Kiểm tra tài liệu/cấu hình AI tại root bằng `python3 Tools/check-ai-docs.py` (Python 3.11+). Script kiểm tra link local, cấu hình skill/agent, MCP, catalog, nguồn Git Dreamy, manifest và lock. Script không sửa file, không gọi network/model và không chạy Unity. CI [AI documentation](../.github/workflows/ai-docs.yml) chạy cùng lệnh; thêm `python3 Tools/sync-ai-skills.py --check` để kiểm bản Claude. Đây là bước kiểm tra riêng cho bộ docs/config, không phải harness toolkit và không chứng minh client đã nạp hay runtime chạy đúng.

Khi thay preset, helper hoặc kiểm tra MCP, chạy thêm `python3 -B -m unittest discover -s Tools/tests -p 'test_*.py'`. Ba test phân biệt trạng thái MCP của checkout sạch, máy đã restore và phần đã stage. Bảy test preset kiểm preview không ghi, merge giữ dữ liệu/lock khác, conflict cần replace có chủ đích, URL SSH giữ pin, embedded shadow, scope registry cũ và Editor đang mở. Check docs đối chiếu pin/closure với [snapshot nguồn](packages/preset-sources.json); cần kiểm Unity consumer riêng khi đổi package/runtime, không dùng catalog revision khác thay metadata của pin.

<a id="kiem-tra-mcp"></a>
### Kiểm tra MCP trước khi commit

- Trước khi mở Unity, `python3 Tools/check-ai-docs.py` báo lỗi nếu có cờ đã restore nhưng không có DLL NuGet. Có DLL cục bộ chưa chứng minh đủ dependency.
- Sau khi stage, chạy `python3 Tools/check-ai-docs.py --staged-mcp`. Riêng bước MCP đọc `ProjectSettings/ProjectSettings.asset` từ Git index và bỏ qua DLL cục bộ. Những kiểm tra khác vẫn đọc thư mục làm việc. Lệnh này cần Git.
- Nếu kiểm tra báo lỗi, xem `git diff --cached -- ProjectSettings/ProjectSettings.asset`. Khi cờ mới do Editor thêm nằm ở hunk riêng, dùng `git restore --staged -p -- ProjectSettings/ProjectSettings.asset` để bỏ riêng hunk đó khỏi commit. Nếu HEAD đã chứa cờ hoặc cùng dòng còn có define của game, chỉnh riêng `UNITY_MCP_READY` và `UNITY_MCP_DEPS_<số>`, giữ nguyên define khác, stage lại phần sửa rồi kiểm tra lại.

### Kiểm tra Unity theo phạm vi

| Thay đổi | Kiểm tra nhỏ nhất phù hợp |
| --- | --- |
| Tài liệu, skill, config discovery | Link, cấu trúc, parser, nguồn/adapter đồng bộ; không cần chạy gameplay test |
| Logic C# thuần | Fixture pure C#/EditMode, dependency fake khi phù hợp |
| Serialized field/type, prefab/editor | EditMode/Editor integration với dữ liệu đại diện, GUID/reference/override và migration |
| Async, scene, pool, input, MonoBehaviour lifecycle | PlayMode có setup/teardown, cancellation và fixture deterministic |
| UI presentation | Screenshot thật, input, ma trận aspect/safe-area/content và shared consumers bị ảnh hưởng |
| Dependency/platform/build | Resolve/compile consumer thích hợp và build target bị ảnh hưởng; hành vi native/performance cần device/profiling |

Trước khi sửa, kiểm Git status và nguyên nhân có bằng chứng, giữ thay đổi không liên quan. Sau khi sửa, review diff và chạy kiểm tra chứng minh hành vi; không viết test chỉ phản chiếu implementation hoặc mở rộng kiểm tra khi chưa có lý do mới.

Ghi command/tool, version/revision hoặc fingerprint của input, kết quả thực tế và giới hạn. Báo `pass`, `fail`, `degraded` hoặc `not-run` đúng với bằng chứng; static pass không chứng minh gameplay/device. Chỉ tái sử dụng kết quả khi input liên quan còn khớp. Tách rõ observed, intended và unknown trong tài liệu/API claims; compatibility snapshot cũ cần đối chiếu source đúng commit.

Không chạy batchmode vào project đang mở trong Editor. Không đọc/thu transcript hoặc gọi model nền để kiểm tra hướng dẫn; file MCP/config tồn tại chưa chứng minh client đã nạp hoặc kết nối live. Log/artifact chia sẻ không chứa credential, PII hay save người chơi.

### Kiểm tra thay đổi

- Chờ compile xong và kiểm tra Console không có lỗi mới.
- Chạy BootstrapScene, thử Home → Demo/Shop/Settings, Back và mở lại panel cache.
- Với thay đổi service/save/presenter, chạy test liên quan ở **Window > General > Test Runner > EditMode**. Test hiện có: `TemplateSaveTests`, `InstallerOwnershipTests`, `HomePresenterLifecycleTests`, `UnityPoolServiceTests`, `ShopBillingTests`, `PackageUpgradeTests`.
- Với scene/prefab/async UI, kiểm tra PlayMode; với content/build, thử Existing Build và player đúng target.
- Test package upstream là phạm vi khác với regression của host; không suy ra mọi test package đã pass khi chỉ chạy test template.

Kiểm tra whitespace/diff nhanh từ thư mục root:

```bash
git diff --check
git diff -- README.md
```

### Lỗi thường gặp

| Hiện tượng | Cách kiểm tra |
| --- | --- |
| Package Git không tải được | Git/PATH, mạng, quyền repository và URL/tag trong manifest. |
| Type/namespace không tồn tại | Console compile, phiên bản đã resolve, asmdef reference và platform/define constraint. |
| Bootstrap Failed hoặc thiếu service | Chạy từ BootstrapScene, đọc exception đầu tiên; kiểm tra FeedbackHost prefab và JSON config. |
| Không tải được panel/asset | Address, entry/folder trong group, active profile, Play Mode Script và content build đúng target. |
| Panel không có nghiệp vụ hoặc input gọi hai lần | Presenter factory đã gán chưa, registration đúng panel type, listener có được gỡ và presenter có bị tạo thủ công thêm không. |
| Icon Shop trống | Icon Atlas/Fallback trên prefab, `iconKey`, tên sprite và Pack Preview. |
| Đóng panel rồi async vẫn cập nhật UI | Token theo lần mở, Dispose/unsubscribe, guard sau await; OnDestroy không đủ cho panel cache. |
| UI không bấm được | EventSystem, input module, raycast target, Canvas và overlay đang chặn input. |
| Save không hoạt động | Exception đọc/ghi, schema/codec, đường dẫn lưu và trạng thái Load của Demo; giữ dữ liệu lỗi để chẩn đoán. |
| Mua IAP thành công khi chưa nối SDK | Gateway mặc định giả lập cả trong Release. Dùng save thử nghiệm và xem [điều kiện build](build-and-verification.md). |

[← Mục lục](../README.md)
