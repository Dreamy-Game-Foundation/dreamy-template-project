# Cài đặt và chạy lần đầu

### Yêu cầu

- Unity **6000.4.12f1**, theo [ProjectVersion.txt](../ProjectSettings/ProjectVersion.txt).
- Git được cài và nằm trong PATH để Unity Package Manager tải dependency từ GitHub.
- Kết nối mạng và quyền truy cập các repository package nếu repository yêu cầu đăng nhập.
- Cài Android Build Support hoặc iOS Build Support trong Unity Hub khi làm việc với nền tảng tương ứng. Build/sign iOS cần môi trường macOS và Xcode.
- Kiểm tài liệu/config AI bằng Python **3.11+** nếu cần; không cần Python, Node hay toolkit global chỉ để mở/chạy game trong Unity.

### Mở project

1. Clone repository hoặc sao chép template, giữ `Assets`, `Packages`, `ProjectSettings`, các file `.meta` và thư mục ẩn `.agents`, `.claude`, `.codex` nếu dùng AI. Không copy `Library`, `Temp`, `Logs` hoặc `UserSettings` từ máy khác.
2. Trong Unity Hub, chọn **Add project from disk**, trỏ tới thư mục chứa ba thư mục trên rồi mở bằng đúng phiên bản Unity.
3. Chờ import asset và Package Manager resolve dependency. Kiểm tra Console trước khi chạy.
4. Mở [BootstrapScene](../Assets/_Project/Scenes/BootstrapScene.unity), vào Play Mode.
5. Bootstrap khởi tạo service, tải config rồi chuyển sang [MainScene](../Assets/_Project/Scenes/MainScene.unity). Home cung cấp các lối vào Demo, Shop và Settings.

Dùng BootstrapScene làm scene vào đầu tiên: mở MainScene trực tiếp sẽ thiếu các service do bootstrap cài đặt. `GameInit` đặt `Application.targetFrameRate = 60` trước khi chờ bootstrap.

### Cài hoặc cập nhật package

Project đã khai báo dependency trong [manifest.json](../Packages/manifest.json); không cần cài lại từng package khi clone. [packages-lock.json](../Packages/packages-lock.json) ghi dependency đã resolve, bao gồm commit của package Git.

Để cài một package Dreamy vào project khác: mở **Window > Package Management > Package Manager**, chọn **Install package from git URL** và lấy URL có tag từ manifest. Ví dụ package Core trong template:

```text
https://github.com/Dreamy-Game-Foundation/com.dreamy.core.git#v1.2.0
```

Package Unity như Addressables được cài qua Unity Registry; chọn phiên bản phù hợp với Editor. UniTask hiện được pin bằng URL Git:

```text
https://github.com/Cysharp/UniTask.git?path=src/UniTask/Assets/Plugins/UniTask#e5acc106ee196bc5a32fb14cdf2987b0f96d11e0
```

UniTask và DOTween đều đã pin hash trong manifest; Rainbow Folders còn dùng URL không pin. Khi có yêu cầu nâng package, chọn tag/commit cụ thể, để Unity resolve lại rồi kiểm tra manifest/lock; không coi nhánh mới nhất là API của bản đang cài. Hiện mọi thay đổi package được hoãn theo phạm vi công việc; giữ dependency hiện tại.

Với package có **Samples**, chọn sample cần dùng và **Import** trong Package Manager. Unity thường import vào `Assets/Samples`; các sample đã được tích hợp trong template này nằm ở `Assets/_Project/_Feature`. Khi nâng phiên bản package, đối chiếu sample đã import, asmdef và prefab; tránh import bản thứ hai có cùng tên assembly/type. Không sửa `Library/PackageCache` để làm bản vá lâu dài.

### Dùng AI trên clone mới

Không cần cài lại toàn bộ dreamy-codex-toolkit. Project đã chứa 12 skill, 4 agent, hướng dẫn chung và adapter của hai client. Xem [onboarding cho game mới](agents/new-project.md) để kiểm file portable, chọn context ngắn và tránh nhầm cổng MCP giữa nhiều game.

[← Mục lục](../README.md)
