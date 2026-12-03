# Tổng quan các package

Phiên bản bên dưới lấy từ manifest và package đã resolve tại thời điểm cập nhật README. Khi có khác biệt, kiểm tra manifest, lock file và source package đang cài.

| Package | Phiên bản | Vai trò và cách dùng trong game |
| --- | --- | --- |
| `com.dreamy.core` | 1.2.0 | Service locator, event bus, state machine, lifecycle, logging và contract pooling. Dùng ở composition root hoặc controller cấp cao để kết nối các hệ thống. |
| `com.dreamy.dataconfig` | 1.0.1 | Config JSON có kiểu, chỉ đọc và validation. Dùng cho catalog, chỉ số, level, reward và tuning; đăng ký bảng trước khi khởi tạo config. |
| `com.dreamy.datasave` | 1.0.1 | Lưu/đọc JSON có version, atomic write, migration và codec. Dùng cho tiến trình và trạng thái người chơi. |
| `com.dreamy.assets` | 1.0.1 | Loader Addressables/Resources, cache, request/progress và helper atlas. Xác định chủ sở hữu asset và chính sách giải phóng trước khi dùng. |
| `com.dreamy.ui` | 1.1.0 | Panel, navigation, tab, button, safe area, tween và presenter lifecycle. Mở panel qua manager, đăng ký presenter tại installer. |
| `com.dreamy.audio` | 1.0.5 | Audio library, music/SFX, mixer bus, pooling và component trigger. Cấu hình catalog/key rồi phát âm thanh qua audio service. |
| `com.dreamy.editor-tools` | 1.2.0 | Tiện ích chỉ chạy trong Editor. Dùng cho authoring/workflow; không tham chiếu từ assembly Runtime. |
| `com.dreamy.feature` | 0.2.0 | Contract, dữ liệu, enum và tiện ích chung cho các feature casual. Dùng khi feature cần chia sẻ contract, không đặt logic riêng của game vào đây. |
| `com.dreamy.feature.economy` | 0.8.1 | Resource ID ổn định, wallet lưu qua Datasave và contract cấp tài nguyên chống lặp. Dùng chung một wallet cho Shop và các view số dư. |
| `com.dreamy.feature.settings` | 0.3.0 | Feature MVP cho audio/haptic và hành động nền tảng. Import Settings Feature rồi cung cấp gateway của host. |
| `com.dreamy.feature.shop` | 0.3.0 | Catalog Shop, trao đổi tài nguyên và luồng mua qua gateway. Import Shop Feature, nối catalog, wallet và billing thật của game. |
| `com.dreamy.feedback` | 0.4.1 | VFX, haptic, floating text, icon fly, hiệu ứng màn hình/camera và sequence. Dùng để phản hồi kết quả, giữ nghiệp vụ trong service. |
| `com.dreamy.debugger` | 0.1.7 | Debug overlay, cheat registry, FPS HUD, screenshot và diagnostic report; dùng cấu hình riêng của template trong development/Editor. |

Feature, UI, Economy, Shop, Settings và Editor Tools hiện được lưu cùng project trong `Packages/com.dreamy.*`, để giữ nguồn tích hợp và GUID đã kiểm tra trong template. Manifest dùng đường dẫn `file:` tương đối trong project, không phụ thuộc sandbox trên máy. Các bản embedded đã đối chiếu với remote ngày 2026-11-17; phiên bản nằm trong package.json và thay đổi tích hợp nằm trong CHANGELOG.md. Khi chuyển lại sang Git, chỉ dùng tag/commit đã tồn tại trên remote và resolve lại lock.

Settings 0.3.0 có contract chọn ngôn ngữ tùy chọn. Template chưa cài Localization và không truyền language gateway; giữ giao diện ngôn ngữ ẩn, không import prefab Settings mới có dropdown trong đợt cập nhật này.

Tên package và tên assembly không luôn giống nhau: `com.dreamy.feature.economy` cung cấp assembly `Dreamy.Economy.Runtime`, còn Shop sử dụng `Dreamy.Shop.Runtime`. Chọn reference theo file asmdef thực tế.

### Debugger 0.1.7

Debugger nhận các sửa lỗi truy cập, surface UI và Screenshot mode từ 0.1.5–0.1.7. Screenshot mode mặc định tắt; khi dùng manual Hide UI, `HideGameplayUi` điều khiển phần UI bị ẩn, độc lập với `GameplayUi` dùng cho ảnh xuất. Until restored là mặc định của manual hide; giữ cách khôi phục bằng F8/hold/gesture theo package.

Template giữ cấu hình `Assets/_Project/Data/TemplateDebuggerConfiguration.asset`, gồm RequiredTaps = 5 và PreferenceRevision = 1; mặc định ba tap của package mới chỉ áp dụng cho cấu hình tạo mới. Không reset preference hoặc dữ liệu người chơi khi nâng package. Localization vẫn chưa tích hợp và UI ngôn ngữ Settings vẫn ẩn. Manifest khai báo `com.dreamy.debugger` trong `testables` để chạy test package tại consumer; native screenshot/share trên thiết bị cần kiểm chứng riêng. Kiểm chứng ngày 2026-11-17: 34 test template EditMode, 61 test Debugger EditMode và 37 test PlayMode Screenshot/startup/preferences pass; bootstrap Ready và cheat template đăng ký thành công trong MainScene. Chưa build APK/AAB trong đợt này.

### Dependency và công cụ khác

| Thành phần | Vai trò |
| --- | --- |
| Addressables 2.9.1 | Tải asset theo address, catalog và bundle. |
| UniTask | Async/await theo PlayerLoop của Unity; có assembly tích hợp Addressables. |
| DOTween | Tween UI/feedback; kiểm tra integration và asmdef của bản đang cài trước khi dùng. |
| URP 17.4.0 | Render pipeline; cấu hình mobile tại `Assets/Settings/Mobile_RPAsset.asset`. |
| UGUI 2.0.0 và TextMeshPro | Canvas, layout, Button/Image và text UI. |
| Input System 1.19.0 | Input action và thiết bị; UI cần EventSystem/input module phù hợp. |
| Newtonsoft Json 3.2.2 | Serialize/deserialize JSON cho dữ liệu. |
| Unity Test Framework 1.6.0 | EditMode/PlayMode test. |
| LeanPool | Pool GameObject, dùng qua adapter của project. |
| Odin Inspector, QuickNav, Rainbow Folders, Unity MCP | Công cụ hỗ trợ Inspector, điều hướng, tổ chức và thao tác Editor. |

Unity MCP dùng [IvanMurzak/Unity-MCP](https://github.com/IvanMurzak/Unity-MCP) (`com.ivanmurzak.unity.mcp` 1.17.0), cài từ OpenUPM. Mở **Window → AI Game Dev**, chọn **Custom**, host `http://127.0.0.1:24340`, transport `streamableHttp`, bật **Keep Server Running**. Cấu hình cá nhân nằm trong `UserSettings/AI-Game-Developer-Config.json`; không bật tự sinh skill. `.codex/config.toml` trỏ MCP tới `http://127.0.0.1:24340/mcp` và tắt server Coplay cũ. Mở lại phiên Codex sau khi đổi cấu hình. Nếu mở nhiều project, mỗi project cần cổng riêng.

Dependency NuGet do plugin tự khôi phục vào `Assets/Plugins/NuGet` khi cài lần đầu; thư mục này không đưa vào Git. Plugin cảnh báo khi đường dẫn project chứa dấu cách; kết nối HTTP đã kiểm tra thành công tại project này ngày 2026-12-01.

Unity quản lý dependency bằng `Packages/manifest.json` và `Packages/packages-lock.json`. Ngày 2026-11-17 đã kiểm tra cả 13 package Dreamy trên remote: Assets 1.0.1, Audio 1.0.5, Core 1.2.0, DataConfig/Datasave 1.0.1, Debugger 0.1.7, Editor Tools 1.2.0, Feature 0.2.0, Economy 0.8.1, Settings/Shop 0.3.0, Feedback 0.4.1 và UI 1.1.0. Core pin commit `a491b74282456ddf7a707f5bf4e31f08c589627d` để nhận chỉnh lý changelog; không có thay đổi runtime so với tag 1.2.0.

[← Mục lục](../../README.md)
