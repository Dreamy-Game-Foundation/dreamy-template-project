using System.Collections.Generic;
using UnityEditor;

namespace Rowlan.Tools.QuickNav
{
    // Keep navigation local to the Editor session, including across domain reloads.
    internal sealed class QuickNavSession : ScriptableSingleton<QuickNavSession>
    {
        public List<QuickNavItem> history = new();
        public int selectedTabIndex = -1;
    }
}
