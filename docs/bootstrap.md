# Bootstrap và service

Luồng khởi động hiện tại:

```text
BootstrapScene
  -> GameInstaller: persistence, pooling, audio, feedback
  -> Economy: wallet dùng chung
  -> Đăng ký và tải config
  -> Tạo presenter factory, cài Settings/Shop và presenter của project
  -> BootstrapState.Ready
  -> GameInit gọi SceneLoader.LoadScene(MainScene)
  -> HomeBootstrap mở HomePanel
```

[GameInstaller](../Assets/_Project/Scripts/Bootstrap/GameInstaller.cs) là composition root tồn tại qua các scene. Chỉ đặt một installer trong BootstrapScene; các scene sau dùng service đã được cài. Installer trùng bị từ chối trước khi đăng ký service.

| File partial | Trách nhiệm |
| --- | --- |
| `GameInstaller.cs` | Thứ tự khởi tạo, trạng thái Ready/Failed, cancellation và hook save khi pause/quit. |
| `GameInstaller.Foundation.cs` | Datasave, pooling, audio, feedback, economy và config. |
| `GameInstaller.Features.cs` | Settings, Shop, billing callback và callback entitlement của host. |
| `GameInstaller.Presentation.cs` | Presenter factory, nối factory với PanelManager của scene và Rate Us. |
| `GameInstaller.Services.cs` | Theo dõi quyền sở hữu đăng ký, khôi phục đăng ký trước đó và cleanup theo thứ tự ngược. |

Thêm service trực tiếp bằng helper `RegisterService` trong installer; đánh dấu `ownsInstance` khi project tạo và chịu trách nhiệm dispose instance. Với installer feature tự đăng ký service, dùng `TrackFeatureInstallation` theo mẫu hiện có.

Chỉ resolve `ServiceLocator` ở root, installer hoặc controller cấp cao. Truyền dependency qua constructor/`Initialize` xuống presenter và component nhỏ. View item, object trong pool và VFX nên nhận dữ liệu rõ ràng thay vì tự tìm service toàn cục.

Xem thêm [hướng dẫn bootstrap](../Assets/_Project/Scripts/Bootstrap/README.md).

[← Mục lục](../README.md)
