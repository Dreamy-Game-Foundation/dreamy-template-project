# Dreamy Template cho team · 28/12/2026

**Đủ dùng làm nền cho game casual nội bộ. Chưa đủ bằng chứng để phát hành trực tiếp từ template.** Giữ cách tổ chức hiện tại. Việc đáng làm trước là kiểm tra tự động khi tạo game, phục hồi khi khởi động lỗi và chạy thử bản build trên thiết bị. SDK riêng tiếp tục phụ trách các dịch vụ nền tảng.

## Kết quả quét lại

Bản kiểm tra dùng `37c5d3d` với cờ MCP cục bộ đã bỏ khỏi [PlayerSettings](../ProjectSettings/ProjectSettings.asset). Unity 6000.4.12f1 chạy trên Linux, trong bản sao riêng từ Git không có Library hoặc NuGet lúc đầu. Máy có thể dùng cache UPM chung. [Biên bản kiểm tra](evidence/template-review-37c5d3d.json) ghi phiên bản, phạm vi và kết quả.

| Hạng mục | Kết quả |
| --- | --- |
| Dependency | 13/13 package Dreamy dùng UPM Git, khớp manifest, lock và metadata đã tải. Sau import, lock giữ nguyên. Core 1.3.0 cấp chung một pool cho hai interface, chỉ một đăng ký chịu trách nhiệm dispose. Snapshot compatibility trong `.agents` còn ghi Core 1.1.2. Tra [nguồn đang dùng](packages/preset-sources.json) trước khi dùng API. |
| [Cấu trúc](project-structure.md) | 10 asmdef dưới `_Project`, không thấy Runtime tham chiếu trực tiếp assembly Editor. Giữ [GameInstaller](../Assets/_Project/Scripts/Bootstrap/GameInstaller.cs) làm nơi lắp ghép service, presenter theo lần mở panel, config và save tách riêng. [Các sample đã tùy biến](../Assets/_Project/_Feature/README.md) có owner riêng. |
| Scene và asset | Unity quét 4 scene, 22 prefab, 375 GameObject kể cả object tắt. Không phát hiện missing script hay tham chiếu object bị đứt trên component. [Build Settings](../ProjectSettings/EditorBuildSettings.asset) bật BootstrapScene rồi MainScene. Cả 8 địa chỉ asset trong [Address.cs](../Assets/_Project/Scripts/Bootstrap/Address.cs) khớp entry trực tiếp hoặc qua thư mục. |
| Test | EditMode template 35/35. PlayMode 21/21 gồm 4 template, 9 UI và 8 Feedback. Bài thử riêng 1/1 đi từ Bootstrap tới Home, mở Settings hai lần, Demo và Shop, đóng từng panel và trở lại cùng Home. Bài thử dùng sự kiện nút trong Editor, chưa kiểm cảm ứng trên thiết bị. |
| Android | [Android Release](<../Assets/Settings/Build Profiles/Android Release.asset>) chọn AAB, tắt Development và debugging. [APK P2 cũ](evidence/android-p2-2026-12-28.json) có dung lượng 54.614.435 byte khi tắt Development. Manifest và lock hiện đã đổi. Chưa đo lại bản mới hay kích thước tải từ store. |

## CI và lần mở đầu

[Run #8](https://github.com/Dreamy-Game-Foundation/dreamy-template-project/actions/runs/52205905656) dừng ở bước kiểm tài liệu. Cả `e3a874d` và `37c5d3d` đều lưu cờ đã restore cho 19 target nhưng bỏ qua DLL trong Git. Checkout sạch tái hiện lỗi. Bản đã bỏ cờ qua kiểm tra local và tự restore 45 DLL khi mở Unity. Cảnh báo Node của checkout là vấn đề riêng.

- Sau khi stage, chạy `python3 Tools/check-ai-docs.py --staged-mcp` theo [hướng dẫn](verification.md#kiem-tra-mcp). Không đưa DLL, lịch sử QuickNav hoặc define do resolver sinh vào commit.
- [Workflow](../.github/workflows/ai-docs.yml) hiện kiểm docs, pin, bản sao skill và test Python. Thay đổi C# hoặc prefab đơn thuần chưa kích hoạt kiểm tra Unity.
- Khi bổ sung runner Unity, kiểm tra quyền tải 13 repo và khởi động từ cache trống. Resolver MCP 2.3.0 bỏ qua tải NuGet khi `CI`, `GITHUB_ACTIONS` hoặc `TF_BUILD` là `true` và giả định DLL đã có. `UNITY_MCP_DISABLE=1` cũng bỏ qua resolver. Trong lần thử này máy local restore trước rồi mới tắt MCP cho PlayMode. Cần xác minh riêng bước chuẩn bị dependency trên runner.

## Nên bổ sung theo thứ tự

| Thứ tự | Rủi ro hiện tại | Tính năng và tiêu chí nghiệm thu |
| --- | --- | --- |
| 1. Kiểm tra trước build | [PlayerSettings](../ProjectSettings/ProjectSettings.asset) giữ DefaultCompany, tên và Cloud ID mẫu. [Addressables](../Assets/AddressableAssetsData/AddressableAssetSettings.asset) dùng tùy chọn máy khi build cùng player. | Thêm trình kiểm tra cấu hình game mới trong Editor và dùng lại trong CI. Báo chính xác ID, profile, scene hoặc address sai. Build content theo target rõ ràng, kiểm tra catalog và bundle trong artifact. Cài hai game cạnh nhau, không dùng chung save. |
| 2. Khôi phục khi khởi động lỗi | [GameInit](../Assets/_Project/Scripts/Bootstrap/GameInit.cs) và [HomeBootstrap](../Assets/_Project/Scripts/Home/HomeBootstrap.cs) có thể chờ vô hạn nếu thiếu installer. Khi bootstrap thất bại chỉ ghi log. | Dùng màn hình lỗi tối thiểu không phụ thuộc vào panel hay config đang hỏng. Kiểm thử thiếu installer, JSON lỗi, panel mất và thử lại sau khi dọn service. Không để màn hình trống hoặc đăng ký service hai lần. |
| 3. Lưu khi tạm dừng | [GameInstaller](../Assets/_Project/Scripts/Bootstrap/GameInstaller.cs) gọi SaveAll trực tiếp khi pause và quit. Nếu ghi một file gặp lỗi, vòng lặp có thể dừng trước các save sau. [Test hiện có](../Assets/_Project/Tests/Editor/TemplateSaveTests.cs) đã giữ nguyên save phiên bản mới hơn. | Kiểm thử hết dung lượng, hỏng file chính và backup, pause liên tiếp, mở lại sau khi ứng dụng bị đóng. Dùng cơ chế backup hiện có của Datasave. Game quyết định thông báo, thử lại và migration, tránh tự xóa dữ liệu. |
| 4. Test luồng game và dung lượng | Bài thử điều hướng hiện chạy riêng bên ngoài repo. Số đo APK cũ không phản ánh mọi thay đổi mới. | Đưa bài thử vào CI với vùng save riêng. Chạy EditMode, PlayMode và kiểm tra trên Android thật. Lưu BuildReport, dung lượng native và bundle theo cùng target, kiến trúc và profile qua mỗi bản. |
| 5. Mẫu vòng chơi tùy chọn | Demo minh họa dữ liệu, chưa có ví dụ trọn vòng cho game theo màn. | Nếu nhiều game cùng cần, thêm mẫu Home → Play → Pause → Result → Retry, có resume và test nhận thưởng một lần. Chọn progression, tutorial, localization hay nhiệm vụ từ [catalog](packages/overview.md) theo game. |

**Ranh giới SDK.** Không cần viết lại billing, consent hoặc restore purchase. Khi tạo game, kiểm tra [thứ tự gắn gateway](../Assets/_Project/Scripts/Bootstrap/GameInstaller.Features.cs). Nếu SDK chưa đăng ký lúc cài Shop, template dùng mua giả lập thành công. Bản phát hành cần kiểm tra trường hợp SDK đến muộn hoặc vắng mặt và khóa giao dịch khi thiếu gateway thật.

**Tách feature khi cần.** [Runtime của template](../Assets/_Project/Scripts/Dreamy.Template.Runtime.asmdef) tham chiếu trực tiếp cả Shop, Settings và Economy. [Preset package](packages/quickstart.md) chỉ giải quyết phần dependency. Khi tạo bản tối giản, bỏ đồng bộ installer, nút Home, asmdef, Addressables và test của feature, sau đó kiểm tra compile và mở Home.

## Dữ liệu cũ cần xem lại

Unity không tra được 13 GUID. Chưa thấy lỗi từ các GUID này trong luồng Home đã thử.

- [JSAMPaths](../ProjectSettings/JSAMPaths.asset) còn hai GUID của script và thư viện JSAM cũ. Manifest hiện không cài JSAM. Có thể bỏ cấu hình này sau khi xác nhận không còn quy trình import cũ.
- [DefaultVolumeProfile](../Assets/Settings/DefaultVolumeProfile.asset) còn bốn GUID script thiếu ở các sub-asset ngoài 19 mục trong danh sách hiệu ứng. Unity trả về 9 mục null trong 29 đối tượng khi tải toàn bộ file. Hai số đếm đo hai việc khác nhau.
- [PC_Renderer](../Assets/Settings/PC_Renderer.asset) còn bảy GUID ở nhóm tài nguyên debug probe volume. Trước khi dọn hai asset URP, so sánh bản serialize bằng đúng phiên bản Editor trên bản sao và kiểm tra hình ảnh cả PC và Mobile. Tránh xóa tay các trường YAML.

## Dọn dẹp P2

- Ghim Rainbow Folders theo commit `3aea959649c7` trong lock. Bỏ AI Navigation, Multiplayer Center và Visual Scripting. Game cần tính năng này có thể cài lại qua UPM.
- Gỡ mục `T.unity` khỏi [Build Settings](../ProjectSettings/EditorBuildSettings.asset), group Addressables ẩn không dùng, thư mục trống cũ và ví dụ CW, LeanPool, TMP. Quét 81 GUID của nhóm đã dọn, không thấy tham chiếu từ các file còn lại trong Assets và ProjectSettings. Giữ `SampleSceneProfile` do URP dùng và giữ BuildReport để phân tích build trong Editor.
- QuickNav giữ lịch sử và tab đang chọn trong phiên Editor. Favorites và giới hạn số mục vẫn nằm trong [Preferences](<../Assets/Rowlan/Tools/QuickNav Data/Preferences.asset>).
- [magic SDF](<../Assets/_Project/Fonts/magic SDF.asset>) vẫn dùng atlas tĩnh hiện có. Đã gỡ tham chiếu Editor bị thiếu, giữ chuỗi GUID nguồn để có thể nối lại. Chưa tìm thấy file nguồn Sansus Blu Regular. Muốn tạo thêm glyph cần có nguồn được phép sử dụng hoặc chọn font thay thế.

## Lịch sử kiểm tra trước khi nâng Core và MCP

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
