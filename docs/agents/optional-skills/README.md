# Tài liệu chuyên biệt — đọc khi cần

31 hướng dẫn dưới đây là tài liệu thường, nằm ngoài thư mục skill discovery của Codex/Claude. Không được nạp toàn bộ theo mặc định và không cần cài lại để đọc.
Chỉ mở guide liên quan khi tác vụ yêu cầu; source/API/package phải được xác minh theo version đang cài. Giữ package-first và owner của template.

Ví dụ: thêm Daily Reward → `dreamy-feature` tra catalog → mở guide daily reward + API package. Sửa layout → `dreamy-ui` mở guide responsive. Một null-check không cần các guide này.

| Chủ đề | Hướng dẫn |
| --- | --- |
| architecture-patterns | [Chọn pattern khi owner/dependency thực sự cần](architecture-patterns/GUIDE.md) |
| dreamy-audio | [Music/SFX, mixer, preference và playback owner](dreamy-audio/GUIDE.md) |
| dreamy-base | [Foundation package và compatibility](dreamy-base/GUIDE.md) |
| dreamy-editor-tools | [Public Editor Tools API và kiểm tra capability](dreamy-editor-tools/GUIDE.md) |
| dreamy-feedback | [Haptic, camera/UI/VFX feedback và cleanup](dreamy-feedback/GUIDE.md) |
| dreamy-localization | [Key, locale, fallback, font và UI rebinding](dreamy-localization/GUIDE.md) |
| dreamy-mobile | [Input, safe area và giới hạn mobile](dreamy-mobile/GUIDE.md) |
| dreamy-package-maintainer | [Manifest, asmdef, semver và consumer verification](dreamy-package-maintainer/GUIDE.md) |
| dreamy-testing | [Chi tiết test package/data/migration](dreamy-testing/GUIDE.md) |
| progression | [Unlock, quest, milestone và save/config split](progression/GUIDE.md) |
| system-daily-reward | [Claim window, streak, time source và duplicate claim](system-daily-reward/GUIDE.md) |
| system-settings | [Preference, persistence và runtime application](system-settings/GUIDE.md) |
| system-shop | [Offer, purchase transaction và reward owner](system-shop/GUIDE.md) |
| tutorial | [Step/gate, input block và persistence](tutorial/GUIDE.md) |
| unity-addressables | [Handle, group/profile/catalog và content build](unity-addressables/GUIDE.md) |
| unity-animation | [Animator/clip/event và gameplay authority](unity-animation/GUIDE.md) |
| unity-camera | [Framing, follow, shake và aspect](unity-camera/GUIDE.md) |
| unity-editor-tooling | [Editor API, Undo/dirty/save và runtime split](unity-editor-tooling/GUIDE.md) |
| unity-foundations | [Project structure, assemblies và lifecycle nền tảng](unity-foundations/GUIDE.md) |
| unity-input-system | [Action map, touch và modal/input mode](unity-input-system/GUIDE.md) |
| unity-mcp | [Đúng Editor/project, state và mutation có phạm vi](unity-mcp/GUIDE.md) |
| unity-memory | [GC, asset lifetime và profiling memory](unity-memory/GUIDE.md) |
| unity-physics | [Rigidbody, collider, query và fixed step 3D](unity-physics/GUIDE.md) |
| unity-physics2d | [Physics 2D và tilemap collision](unity-physics2d/GUIDE.md) |
| unity-profiling | [CPU/GPU/GC/loading và bằng chứng trước/sau](unity-profiling/GUIDE.md) |
| unity-scene-prefab | [Nested/variant ownership, overrides và references](unity-scene-prefab/GUIDE.md) |
| unity-serialization | [Field/type identity, GUID và migration](unity-serialization/GUIDE.md) |
| unity-ui | [Canvas/layout/TMP/raycast và lifecycle](unity-ui/GUIDE.md) |
| unity-ui-reskin | [Restyle prefab/font/outline từ reference](unity-ui-reskin/GUIDE.md) |
| unity-ui-responsive | [Aspect/safe area/content và shared consumers](unity-ui-responsive/GUIDE.md) |
| unity-vfx-authoring | [Editable VFX prefab và visual/lifetime verification](unity-vfx-authoring/GUIDE.md) |

[12 skill mặc định và cách chọn](../task-routing.md). Guide giữ các reference/asset cần thiết của bản nguồn; không dùng tên skill trong guide làm bằng chứng package đã cài hoặc API tương thích.
