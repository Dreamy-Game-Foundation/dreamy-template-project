# UniTask

UniTask giúp viết tác vụ async theo PlayerLoop, phù hợp tải config/asset, chờ bootstrap và luồng UI. Namespace là `Cysharp.Threading.Tasks`; asmdef dùng async cần reference `UniTask`.

Ví dụ delay gắn với vòng đời component:

```csharp
using System;
using System.Threading;
using Cysharp.Threading.Tasks;
using UnityEngine;

public sealed class AsyncUiExample : MonoBehaviour
{
    private void Start()
    {
        RunAsync(this.GetCancellationTokenOnDestroy()).Forget();
    }

    private async UniTask RunAsync(CancellationToken token)
    {
        try
        {
            await UniTask.Delay(300, cancellationToken: token);
            token.ThrowIfCancellationRequested();
            Debug.Log("Owner vẫn còn hoạt động.");
        }
        catch (OperationCanceledException) when (token.IsCancellationRequested) { }
        catch (Exception exception) { Debug.LogException(exception, this); }
    }
}
```

- Ưu tiên trả về `UniTask`/`UniTask<T>` để caller await và nhận lỗi. Dùng `.Forget()` ở ranh giới event/lifecycle với cách báo lỗi rõ ràng.
- Truyền CancellationToken xuyên suốt. Token OnDestroy không tự hủy tác vụ khi panel chỉ đóng hoặc được cache; presenter cần token riêng cho mỗi lần mở.
- Hủy và dispose CancellationTokenSource khi owner kết thúc; guard chống double click hoặc tác vụ trùng.
- Sau await, kiểm tra cancellation/dispose trước khi chạm View. Không dùng `.Wait()`, `.Result` hoặc `Thread.Sleep` trên main thread.
- Không await lặp lại cùng một UniTask nếu chưa dùng cơ chế chia sẻ được hỗ trợ; tạo operation mới hoặc dùng cơ chế cache phù hợp.
- Không thao tác Unity object từ worker thread. Dùng timing phù hợp; UI vẫn chạy trên main thread.

Project minh họa cancellation ở SceneLoader và UILoadingScreen. SceneLoader cho operation scene đã bắt đầu hoàn tất/activate khi hủy, vì Unity không hủy được scene load thực sự.

Xem [UniTask README chính thức](https://github.com/Cysharp/UniTask).

[← Mục lục](../README.md)
