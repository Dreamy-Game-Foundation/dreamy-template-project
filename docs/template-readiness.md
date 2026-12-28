# Dreamy Template cho team · 28/12/2026

**Có thể dùng làm nền cho game casual nội bộ sau khi loại trạng thái máy khỏi lần commit.** Bootstrap, cấu hình, lưu dữ liệu, UI và các luồng Shop, Settings đã có ví dụ chạy được. Trước khi dùng làm bản mẫu phát hành, cần tách giao dịch giả lập và thiết lập danh tính riêng cho game.

## Trước khi chia sẻ template

1. **Kiểm tra phần đã stage.** Trên máy khảo sát, `ProjectSettings/ProjectSettings.asset` đang có `UNITY_MCP_READY` và `UNITY_MCP_DEPS_61` ở nhiều target. DLL trong `Assets/Plugins/NuGet` bị ignore. Giữ các cờ này cục bộ để clone mới có thể restore theo [hướng dẫn lần đầu](getting-started.md). Bản sao sạch qua kiểm tra CI cục bộ. Thêm lại hai file đã stage khiến kiểm tra dừng ở cờ MCP. Lịch sử QuickNav cũng là dữ liệu máy. Kiểm tra bằng `git diff --cached` trước khi commit.
2. **Giữ cả manifest và lock.** UPM tải cả 13 package Dreamy bằng Git. Máy thành viên cần quyền đọc từng repo. Chạy `python3 Tools/check-ai-docs.py` trên checkout sạch trước khi mở Unity. [Danh sách phiên bản](packages/overview.md) và [snapshot](packages/preset-sources.json) ghi revision cài đặt. Bảng compatibility trong `.agents` là tài liệu lịch sử, còn ghi UI 0.1.1 và chưa có nhóm Feature.
3. **Tách kiểm tra Editor khỏi kết nối MCP.** Khi test không cần MCP, có thể đặt `UNITY_MCP_DISABLE=1` cho riêng tiến trình test sau khi restore. Bản MCP 2.0.1 cũng bỏ qua resolver NuGet khi bật cờ này. Xác minh riêng quy trình restore trên runner CI mới trước khi bật job Unity.

## Trước khi tạo game hoặc build Release

| Ưu tiên | Phát hiện | Cách nghiệm thu |
| --- | --- | --- |
| Chặn phát hành | [Gateway Shop](../Assets/_Project/Scripts/Bootstrap/GameInstaller.Features.cs) mặc định trả ID giả và có thể cấp thưởng thật vào save trên mọi nền tảng. [Test hiện tại](../Assets/_Project/Tests/Editor/ShopBillingTests.cs) chủ động yêu cầu giả lập thành công. | Chỉ cho phép giả lập trong Editor hoặc build QA có chủ đích. Release chưa có gateway thật phải ẩn mua hoặc báo không khả dụng. Kiểm thử không cấp hàng nếu chưa xác thực và không cấp hai lần cho một giao dịch. |
| Khi tạo game | [PlayerSettings](../ProjectSettings/ProjectSettings.asset) còn DefaultCompany, DreamyTemplateProject, application ID URP mẫu và liên kết Unity Cloud của template. | Đổi company, product, ID từng nền tảng, version, icon, liên kết Cloud và vùng lưu. Cài cạnh game khác và xác nhận không dùng chung save hoặc dự án dịch vụ. |
| Khi chọn tính năng | [SettingsPlatformGateway](../Assets/_Project/_Feature/Settings/SettingsPlatformGateway.cs) tắt consent, restore purchase, store và review. Hiệu ứng entitlement trong Shop là log mẫu. | Kết nối SDK theo game hoặc ẩn tính năng. Đổi catalog, product ID và callback trước khi bật bán hàng. |
| Trước build tự động | Addressables đang dùng tùy chọn máy cho việc build cùng player. CI trong repo kiểm tài liệu, pin và preset bằng Python. | Đặt bước build content rõ ràng cho từng target. Thêm job Unity chạy EditMode, PlayMode và khởi động từ BootstrapScene trong tiến trình độc lập. Kiểm tra APK trên thiết bị và AAB Release riêng. |

## Cấu trúc nên giữ

- [GameInstaller](../Assets/_Project/Scripts/Bootstrap/GameInstaller.cs) điều phối đăng ký và giải phóng service. Tiếp tục dùng presenter factory cho Home, Demo, Settings và Shop. Giữ config tĩnh, save và runtime state ở owner hiện có.
- [Project structure](project-structure.md) phân biệt code game với [sample đã tùy biến](../Assets/_Project/_Feature/README.md). Trong 10 asmdef dưới `_Project` không thấy tham chiếu Editor trực tiếp từ Runtime. Hai scene bật theo thứ tự BootstrapScene, MainScene. Mobile và PC có URP asset riêng.
- Dùng [ba preset](packages/quickstart.md) khi game mới cần ít tính năng hơn. Với template đầy đủ, gỡ đăng ký installer, nút Home, reference asmdef, Addressables và test liên quan trước khi bỏ một feature. Chỉ xóa package sẽ làm hỏng compile.

## Dọn dẹp P2

- Ghim Rainbow Folders theo commit `3aea959649c7` trong lock. Bỏ AI Navigation, Multiplayer Center và Visual Scripting. Game cần tính năng này có thể cài lại qua UPM.
- Gỡ mục `T.unity` khỏi [Build Settings](../ProjectSettings/EditorBuildSettings.asset), group Addressables ẩn không dùng, thư mục trống cũ và ví dụ CW, LeanPool, TMP. Quét 81 GUID của nhóm đã dọn, không thấy tham chiếu từ các file còn lại trong Assets và ProjectSettings. Giữ `SampleSceneProfile` do URP dùng và giữ BuildReport để phân tích build trong Editor.
- QuickNav giữ lịch sử và tab đang chọn trong phiên Editor. Favorites và giới hạn số mục vẫn nằm trong [Preferences](<../Assets/Rowlan/Tools/QuickNav Data/Preferences.asset>).
- [magic SDF](<../Assets/_Project/Fonts/magic SDF.asset>) vẫn dùng atlas tĩnh hiện có. Đã gỡ tham chiếu Editor bị thiếu, giữ chuỗi GUID nguồn để có thể nối lại. Chưa tìm thấy file nguồn Sansus Blu Regular. Muốn tạo thêm glyph cần có nguồn được phép sử dụng hoặc chọn font thay thế.

## Bằng chứng tích hợp

Kiểm tra trên Linux với Unity 6000.4.12f1, từ bản sao của `340c6dec` và các thay đổi UPM. Không đưa hai file đã stage của máy vào bản sao. Không có Library hay DLL NuGet trong project lúc đầu. Unity có thể tận dụng cache toàn máy.

| Kiểm tra | Kết quả |
| --- | --- |
| UPM và liên kết | 13/13 package Git khớp commit và dependency khai báo. 51 GUID Dreamy được tham chiếu trước chuyển đổi vẫn có trong nguồn mới. Kiểm tra tĩnh tìm thấy cả 8 đường dẫn asset trong Address.cs, kể cả entry qua thư mục. |
| Lần mở đầu | Restore 45 DLL NuGet. 34/34 test EditMode của template đạt. |
| EditMode sau tích hợp UI | Template 34/34, UI 75/75, Debugger 100 đạt và 2 bỏ qua do chỉ kiểm tra khóa file Windows. |
| PlayMode | 12/12 đạt gồm 3 test Shop, 3 test input và 6 test presenter. Xem [biên bản kiểm tra](evidence/upm-2026-12-28.json). |
| Điều hướng | Bài kiểm tra tạm chạy riêng đạt 1/1. BootstrapScene → MainScene → Home, mở và đóng Settings hai lần, Demo và Shop, quay lại đúng Home đã cache. Gọi sự kiện nút bằng code. Chưa kiểm thử thao tác tay hoặc hình ảnh trên thiết bị. |
| Android | Build APK Development IL2CPP ARM64 đạt, gồm 9 preset UI. Xác minh chữ ký và kiểm tra APK có catalog cùng 3 bundle Addressables. Min SDK 25, target 36. Chưa chạy trên thiết bị, chưa build Release hoặc iOS. |

Lượt thử đầu thiếu Button Feedback Library và gặp lỗi kết nối MCP. Đã thêm cấu hình mẫu UI 1.3.0 với 9 preset, giữ GUID của bộ asset sandbox `68c7d8c5` và mặc định SoftPress. Các lượt kiểm tra EditMode và PlayMode mở rộng dùng tên sản phẩm tạm để tách save và tắt MCP sau khi restore.

Một lượt ghép bài điều hướng tạm với bộ regression thất bại và Editor thoát với signal 11 sau khi ghi XML. Bài tạm đã tìm nhầm trường `closeButton` ở Demo, nơi prefab dùng `UIButtonClosePanel`. Chạy lại bằng nút thực tế trong tiến trình riêng. Chưa xác định nguyên nhân crash. Không dùng kết quả lượt ghép để chứng nhận test chạy chung.
