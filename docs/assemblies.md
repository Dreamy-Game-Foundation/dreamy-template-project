# Assembly Definition — asmdef

Asmdef chia script thành assembly có dependency rõ ràng, giúp kiểm soát ranh giới module và phạm vi compile. Namespace và assembly là hai khái niệm khác nhau: có `using` chưa đủ nếu thiếu reference assembly.

Template có [Dreamy.Template.Runtime.asmdef](../Assets/_Project/Scripts/Dreamy.Template.Runtime.asmdef) cho code game và [Dreamy.Template.Editor.Tests.asmdef](../Assets/_Project/Tests/Editor/Dreamy.Template.Editor.Tests.asmdef) cho EditMode test. Các sample `_Feature` có assembly integration riêng.

### Tạo assembly cho feature

Trong folder script feature, chọn **Create > Scripting > Assembly Definition**, đặt tên rõ ràng và thêm reference tối thiểu. Ví dụ khởi đầu cho UI feature mới; thêm assembly service/config nếu code thực sự dùng:

```json
{
  "name": "Game.Feature.Inventory.Runtime",
  "rootNamespace": "Game.Feature.Inventory",
  "references": [
    "Dreamy.UI.Runtime",
    "Dreamy.UI.Presentation",
    "UniTask",
    "Unity.TextMeshPro",
    "UnityEngine.UI"
  ],
  "autoReferenced": true
}
```

| Code sử dụng | Reference cần kiểm tra |
| --- | --- |
| UniTask cơ bản | `UniTask` |
| Addressables + ToUniTask | `Unity.Addressables`, `Unity.ResourceManager`, `UniTask`, `UniTask.Addressables` |
| Panel/presenter | `Dreamy.UI.Runtime`, `Dreamy.UI.Presentation` |
| TextMeshPro / Button, Image | `Unity.TextMeshPro` / `UnityEngine.UI` |
| Shop / wallet | `Dreamy.Shop.Runtime` / `Dreamy.Economy.Runtime` |
| Sample Shop của template | `Dreamy.Feature.Shop.Integration.Runtime` |

Assembly chỉ tham chiếu một chiều: host nối feature/package; package không tham chiếu code project. Nếu hai feature phụ thuộc vòng tròn, tách contract chung hoặc chuyển việc kết nối lên installer. Assembly có asmdef cũng không thể dựa vào code còn nằm trong `Assembly-CSharp`; chuyển dependency đó vào assembly rõ ràng.

Editor tool cần asmdef riêng với **Include Platforms: Editor**; Runtime không reference UnityEditor hoặc assembly Editor. Khi tạo asmdef cha, kiểm tra các folder con: script có thể đổi assembly và reference đang dùng sẽ cần điều chỉnh. Không đổi/xóa `.meta` của script hoặc asmdef để chữa lỗi reference.

Xem [Unity Assembly Definition](https://docs.unity3d.com/6000.0/Documentation/Manual/assembly-definition-files.html).

[← Mục lục](../README.md)
