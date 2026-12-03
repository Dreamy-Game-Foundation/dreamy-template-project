# Addressables

Addressables tải asset bằng address và quản lý dependency/bundle. Template có settings tại `Assets/AddressableAssetsData`, với `Default Local Group` chứa panel và folder asset.

### Thêm asset và build content

1. Mở **Window > Asset Management > Addressables > Groups**. Project đã có settings; chỉ tạo settings khi tích hợp vào project mới.
2. Chọn prefab/asset và bật **Addressable** trong Inspector, hoặc kéo vào group phù hợp.
3. Đặt address ổn định, cập nhật constant trong `Address.cs`; khi addressable hóa folder, kiểm tra địa chỉ asset con được sinh thay vì đoán từ tên file.
4. Chọn profile, build target và Build/Load Path phù hợp. Local content không cần CDN; remote content cần nơi lưu catalog/bundle và URL thực tế.
5. Trong Groups, chọn **Build > New Build > Default Build Script** để build content cho target hiện tại.
6. Play Mode dùng **Use Asset Database** khi phát triển; dùng **Use Existing Build** để thử content đã build. Kiểm tra tùy chọn build Addressables cùng player trước khi tạo build ứng dụng.

Các key code đang sử dụng gồm `Panel/HomePanel.prefab`, `Panel/FoundationDemoPanel.prefab`, `Panel/ShopPanel.prefab`, `Panel/SettingsPanel.prefab`, `Panel/RateUsPanel.prefab`, `Panel/CoinSuggestionPanel.prefab`, `Panel/GemSuggestionPanel.prefab` và `SpriteAtlas/ShopOfferAtlas.spriteatlasv2`. Folder `Panel`/`SpriteAtlas` cũng có entry trong group. `MainScene` được SceneLoader tải bằng SceneManager và danh sách scene build, không phải bằng Addressables.

Panel đã dùng Dreamy UI thì để manager/loader quản lý việc tải và giải phóng. Đừng release handle hay asset của manager từ code gọi mở panel.

### Ví dụ quản lý handle trực tiếp

Ví dụ dưới dùng Unity Addressables và UniTask, dành cho asset do chính method sở hữu. Không trộn ownership này với cache của loader Dreamy.

```csharp
using System;
using System.Threading;
using Cysharp.Threading.Tasks;
using UnityEngine;
using UnityEngine.AddressableAssets;
using UnityEngine.ResourceManagement.AsyncOperations;

public static class TextureProbe
{
    public static async UniTask InspectAsync(string address, CancellationToken token)
    {
        token.ThrowIfCancellationRequested();
        var handle = Addressables.LoadAssetAsync<Texture2D>(address);
        try
        {
            // Chờ operation xong trước khi release; token không hủy tải Unity.
            var texture = await handle.ToUniTask();
            token.ThrowIfCancellationRequested();
            if (handle.Status != AsyncOperationStatus.Succeeded || texture == null)
                throw new InvalidOperationException($"Không tải được: {address}");
            Debug.Log($"Texture: {texture.width} x {texture.height}");
        }
        finally
        {
            if (handle.IsValid()) Addressables.Release(handle);
        }
    }
}
```

Method này giải phóng asset khi kết thúc; nếu cần hiển thị texture lâu hơn, owner phải giữ handle đến khi View thôi dùng asset. Instance tạo bằng `Addressables.InstantiateAsync` cần `Addressables.ReleaseInstance`; object do pool tạo phải trả về pool. Dọn cả trường hợp lỗi và khi owner kết thúc. Cancellation của caller không có nghĩa operation bên dưới đã dừng.

Xem [tài liệu Addressables 2.9](https://docs.unity3d.com/Packages/com.unity.addressables@2.9/manual/AddressableAssetsGettingStarted.html).

[← Mục lục](../README.md)
