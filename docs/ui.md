# UI feature theo MVP

MVP giúp UI thay đổi layout mà nghiệp vụ vẫn dễ kiểm tra và tái sử dụng.

| Thành phần | Trách nhiệm | Mẫu trong project |
| --- | --- | --- |
| Model / service | Dữ liệu, quy tắc, giao dịch và persistence; không thao tác Button/TMP/Image. | Config, wallet, Shop service, Settings service. |
| View | Hiển thị, binding component Unity và phát event input; không quyết định giao dịch. | `HomePanel` triển khai `IHomeView`; panel trong sample Shop/Settings. |
| Presenter | Nhận event View, gọi service/navigation, xử lý busy/error rồi yêu cầu View render. | `HomePresenter`, presenter Shop/Settings trong package. |
| Installer | Tạo service, cung cấp dependency và đăng ký factory tạo presenter. | `GameInstaller`, `ShopFeatureInstaller`, `SettingsFeatureInstaller`. |

Luồng Shop điển hình:

```text
Người chơi bấm Mua
  -> View phát yêu cầu
  -> Presenter gọi Shop service
  -> Service kiểm tra catalog/wallet hoặc gọi purchase gateway
  -> Presenter cập nhật View và phát feedback theo kết quả
```

View không tự trừ tiền hay cấp item. Service trả kết quả nghiệp vụ; Presenter chuyển kết quả đó thành loading, thông báo, số dư và feedback.

### Ví dụ thật: Home

Đọc [IHomeView](../Assets/_Project/Scripts/Home/IHomeView.cs), [HomePanel](../Assets/_Project/Scripts/Home/HomePanel.cs), [HomePresenter](../Assets/_Project/Scripts/Home/HomePresenter.cs) và [HomeNavigator](../Assets/_Project/Scripts/Home/HomeNavigator.cs) theo thứ tự này:

1. `IHomeView` khai báo event `DestinationRequested` và method `SetNavigationInteractable`.
2. `HomePanel` nối Button với event, đồng thời cập nhật trạng thái tương tác. Listener được thêm ở OnEnable và gỡ ở OnDisable; giữ lời gọi lifecycle của base panel.
3. `HomePresenter.Show()` subscribe event một lần. Khi nhận input, presenter khóa navigation và gọi navigator.
4. `HomeNavigator` dùng PanelManager để chuyển sang Demo/Shop hoặc mở Settings, có guard chặn transition trùng.
5. Presenter xử lý exception và chỉ bật lại View nếu chưa dispose. `Dispose()` gỡ event và dispose navigator.

Presenter của Home được đăng ký trong `InstallPresentation` bằng đoạn code hiện có:

```csharp
presenterFactory.Register<HomePanel>(view =>
    new HomePresenter(view, new HomeNavigator()));
```

Factory được gán vào PanelManager của scene. Code điều hướng chỉ mở panel; manager tạo và quản lý presenter. Không tạo thêm presenter trong `Awake`/`OnEnable` của panel đã đăng ký factory.

### Tạo UI feature mới

1. Xác định service/model và trạng thái cần lưu; tạo interface View gồm event input và method render.
2. Tạo panel kế thừa `UIPanel`, triển khai interface View; gán Button, TMP, Image trong prefab.
3. Tạo presenter nhận View và service qua constructor, theo contract `IPanelPresenter` của bản UI đang cài.
4. Subscribe trong `Show`, gỡ event trong `Dispose`; cleanup phải chịu được gọi lại. Tác vụ async theo vòng đời panel cần cancellation khi presenter bị dispose.
5. Đăng ký constructor presenter trong factory của installer sau khi dependency/config sẵn sàng. Với feature dùng chung, làm installer riêng như sample Shop.
6. Đưa prefab vào Addressables, thêm constant trong [Address.cs](../Assets/_Project/Scripts/Bootstrap/Address.cs), rồi mở qua PanelManager.
7. Kiểm tra đóng/mở lại, Back, bấm liên tiếp, lỗi service và đóng panel giữa tác vụ async.

`Show` và `Transition` có mẫu sử dụng trong HomeNavigator. `CanCache` quyết định panel có được giữ để mở lại; cache View không đồng nghĩa giữ presenter cũ. Manager giải phóng presenter khi đóng/disable/destroy hoặc mở lỗi, và tạo presenter mới khi mở lại panel cache. Với panel không cache, Destroy được hoãn; kiểm tra Hide/mở lại cần chờ một frame.

Không cập nhật View sau dispose, không subscribe lại mỗi lần render, không dùng polling trong Update để đọc số dư. Presenter/service nên đẩy thay đổi qua event. Test presenter bằng fake View/service để kiểm tra hành vi mà không cần scene; dùng PlayMode cho wiring prefab, animation và navigation.

[← Mục lục](../README.md)
