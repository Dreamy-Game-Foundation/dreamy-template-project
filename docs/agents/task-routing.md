# Chọn tài liệu theo tác vụ

Project có **12 skill mặc định** trong `.agents/skills` và bản đồng bộ `.claude/skills`. Chọn 1–3 skill thực sự liên quan; sửa nhỏ không cần khảo sát lại toàn project hoặc đọc mọi convention.

| Skill | Khi dùng / điểm bắt đầu |
| --- | --- |
| unity-project-analysis | Project lạ hoặc package/platform thay đổi: ProjectVersion, manifest/lock, asmdef |
| dreamy-architecture | Owner, DI, MVP, dependency direction hoặc refactor có rủi ro |
| dreamy-template | GameInstaller, bootstrap, scene loading và feature/presenter wiring |
| dreamy-core | Service registration, EventBus, StateMachine và cleanup |
| dreamy-feature | Tìm package organization và nối feature qua config/save/service/UI |
| dreamy-dataconfig | Typed JSON config, stable ID, validation và registration/load |
| dreamy-datasave | Player state, transaction, schema migration và recovery |
| dreamy-ui | Panel/popup, MVP, navigation, cached View và presenter lifecycle |
| unity-async | UniTask/callback/coroutine, cancellation, failure và owner validity |
| dreamy-assets | Loader, cache, shared load, instantiate và release owner |
| unity-testing | Chọn và chạy kiểm tra nhỏ nhất theo rủi ro |
| production-code-review | Review diff/caller, defect, serialization/lifecycle và verification gap |

Luật chi tiết nằm ở ba trang: [coding convention](coding-conventions.md), [lifecycle/async](lifecycle-and-async.md), [verification](../verification.md). Đọc từng mục khi cần; AGENTS giữ luật bắt buộc ngắn.

## Tài liệu tùy chọn

Tra [mục lục chuyên biệt](optional-skills/README.md) khi làm audio, feedback, localization, daily/shop/settings/tutorial/progression, responsive/reskin, physics, input, animation, camera, memory, profiling, VFX, editor hoặc package maintenance. Đây là tài liệu thường nằm ngoài discovery, không phải 31 skill tự nạp.

- Thêm Daily Reward: `dreamy-feature` → tra catalog/API package → guide daily; thêm `dreamy-ui` khi nối popup và `dreamy-datasave` khi đổi schema.
- Sửa layout: `dreamy-ui` → guide responsive; kiểm ảnh/input theo consumer thay đổi.
- Sửa null-check trong owner đã rõ: đọc source và mục convention cần thiết; không mở lại mọi skill.

## Agent

Xem [ba luồng cụ thể](task-examples.md) khi cần ví dụ thêm panel, config/save hoặc Daily Reward; đây là hướng dẫn tra cứu, không phải benchmark model.

Chỉ có `dreamy_plan`, `dreamy_unity_developer`, `dreamy_tester`, `dreamy_code_reviewer`; Codex config và Claude adapter dùng cùng vai trò. Chỉ delegate khi người dùng yêu cầu; đăng ký agent không tự chạy model.

Danh sách này áp dụng cho project. Skill global của máy và plugin/client có thể tiếp tục xuất hiện; phiên hiện tại có thể còn context cũ. Mở phiên mới sau khi đổi discovery; không chỉnh global skill của các project khác trong đợt rút gọn này.
