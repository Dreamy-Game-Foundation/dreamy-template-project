# Tổng quan các package

Phiên bản bên dưới lấy từ manifest và package đã resolve tại thời điểm cập nhật README. Khi có khác biệt, kiểm tra manifest, lock file và source package đang cài.

| Package | Phiên bản | Vai trò và cách dùng trong game |
| --- | --- | --- |
| `com.dreamy.core` | 1.2.0 | Service locator, event bus, state machine, lifecycle, logging và contract pooling. Dùng ở composition root hoặc controller cấp cao để kết nối các hệ thống. |
| `com.dreamy.dataconfig` | 1.0.2 | Config JSON có kiểu, chỉ đọc và validation. Dùng cho catalog, chỉ số, level, reward và tuning; đăng ký bảng trước khi khởi tạo config. |
| `com.dreamy.datasave` | 1.0.1 | Lưu/đọc JSON có version, atomic write, migration và codec. Dùng cho tiến trình và trạng thái người chơi. |
| `com.dreamy.assets` | 1.0.1 | Loader Addressables/Resources, cache, request/progress và helper atlas. Xác định chủ sở hữu asset và chính sách giải phóng trước khi dùng. |
| `com.dreamy.ui` | 1.3.0 | Panel, navigation, tab, button, safe area, tween và presenter lifecycle. Mở panel qua manager, đăng ký presenter tại installer. |
| `com.dreamy.audio` | 1.1.1 | Audio library, music/SFX, mixer bus, pooling và component trigger. Cấu hình catalog/key rồi phát âm thanh qua audio service. |
| `com.dreamy.editor-tools` | 1.2.0 | Tiện ích chỉ chạy trong Editor. Dùng cho authoring/workflow; không tham chiếu từ assembly Runtime. |
| `com.dreamy.feature` | 0.2.0 | Contract, dữ liệu, enum và tiện ích chung cho các feature casual. Dùng khi feature cần chia sẻ contract, không đặt logic riêng của game vào đây. |
| `com.dreamy.feature.economy` | 0.8.1 | Resource ID ổn định, wallet lưu qua Datasave và contract cấp tài nguyên chống lặp. Dùng chung một wallet cho Shop và các view số dư. |
| `com.dreamy.feature.settings` | 0.3.1 | Feature MVP cho audio/haptic và hành động nền tảng. Import Settings Feature rồi cung cấp gateway của host. |
| `com.dreamy.feature.shop` | 0.3.1 | Catalog Shop, trao đổi tài nguyên và luồng mua qua gateway. Import Shop Feature, nối catalog, wallet và billing thật của game. |
| `com.dreamy.feedback` | 0.4.1 | VFX, haptic, floating text, icon fly, hiệu ứng màn hình/camera và sequence. Dùng để phản hồi kết quả, giữ nghiệp vụ trong service. |
| `com.dreamy.debugger` | 0.3.0 | Debug overlay, cheat registry, FPS HUD, screenshot và diagnostic report; dùng cấu hình riêng của template trong development/Editor. |

Ngày 28/12/2026, UPM đã resolve cả 13 package Dreamy từ Git. [Manifest](../../Packages/manifest.json) ghim tag cho 8 package và commit cho DataConfig, UI, Settings, Shop, Debugger vì phiên bản trong source mới hơn tag ổn định. [Lock](../../Packages/packages-lock.json) ghi commit thực tế. Khi nâng phiên bản, đối chiếu [snapshot](preset-sources.json) và cập nhật các [preset](quickstart.md) có liên quan.

Thư viện [ButtonFeedbackDefaults](../../Assets/Resources/Dreamy/UI/ButtonFeedbackDefaults.asset) dùng 9 preset từ sample Button Feedback của UI 1.3.0, giữ GUID của bộ cấu hình sandbox. SoftPress là mặc định khi thêm component mới. Template giữ nguyên các binding trên prefab hiện có.

Settings có contract chọn ngôn ngữ tùy chọn. Template chưa cài Localization và không truyền language gateway; giữ giao diện ngôn ngữ ẩn, không import prefab Settings mới có dropdown trong đợt cập nhật này.

Tên package và tên assembly không luôn giống nhau: `com.dreamy.feature.economy` cung cấp assembly `Dreamy.Economy.Runtime`, còn Shop sử dụng `Dreamy.Shop.Runtime`. Chọn reference theo file asmdef thực tế.

### Debugger 0.3.0

[TemplateDebuggerConfiguration](../../Assets/_Project/Data/TemplateDebuggerConfiguration.asset) giữ RequiredTaps = 5, PreferenceRevision = 1 và tắt upload. Kiểm tra lại cấu hình chụp màn hình và báo lỗi trước khi bật cho QA. Manifest khai báo UI và Debugger trong `testables`. Xem [kết quả kiểm tra tích hợp](../template-readiness.md).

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
| QuickNav, Rainbow Folders, Unity MCP | Công cụ hỗ trợ Inspector, điều hướng, tổ chức và thao tác Editor. |

Unity MCP hiện là **2.0.1**, cài từ OpenUPM. Hướng dẫn setup, endpoint và bằng chứng live ở [AI setup](../agents/ai-setup.md). Entry Coplay cũ thiếu transport đã bỏ khỏi config project. Không coi cổng mặc định là đúng project khi mở nhiều game cùng lúc.

Dependency NuGet do plugin tự khôi phục vào `Assets/Plugins/NuGet` khi cài lần đầu; thư mục này không đưa vào Git. Plugin cảnh báo khi đường dẫn project chứa dấu cách; kết nối HTTP đã kiểm tra thành công tại project này ngày 2026-12-01.

[← Mục lục](../../README.md)
