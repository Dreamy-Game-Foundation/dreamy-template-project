using System.Collections.Generic;
using UnityEditor;
using UnityEngine;

namespace Rowlan.Tools.QuickNav
{
    public class QuickNavDataManager
    {
        [SerializeField]
        public QuickNavData quickNavData;

        private SerializedObject serializedObject;
        private SerializedObject serializedHistory;

        /// <summary>
        /// Toggle for edit mode. User can override the title of the displayed gameobject name
        /// </summary>
        private bool editModeEnabled = false;

        public void OnEnable()
        {
            ScriptableObjectManager<QuickNavData> settingsManager = new ScriptableObjectManager<QuickNavData>(ProjectSetup.SETTINGS_FOLDER, ProjectSetup.SETTINGS_FILENAME);
            quickNavData = settingsManager.GetAsset();

            serializedObject = new SerializedObject(quickNavData);
            serializedHistory = new SerializedObject(QuickNavSession.instance);
        }

        public void OnDisable()
        {
            serializedHistory?.Dispose();
            serializedObject?.Dispose();
        }

        public void Refresh()
        {
            quickNavData.Refresh();
            GetHistoryList().ForEach(item => item.Refresh());
        }

        public void AddToFavorites(UnityEngine.Object[] objects)
        {
            if (objects == null)
                return;

            foreach (UnityEngine.Object unityObject in objects)
            {
                // add the selected object
                // check if the object is null; would eg be the case of the scene object in the hierarchy
                if (unityObject != null)
                {
                    QuickNavItem navItem = CreateQuickNavItem(unityObject);

                    quickNavData.favorites.Add(navItem);
                }
            }

            // persist the changes
            EditorUtility.SetDirty(quickNavData);
        }

        public QuickNavItem CreateQuickNavItem(UnityEngine.Object unityObject)
        {
            string guid;
            long localId;

            bool isProjectContext = AssetDatabase.TryGetGUIDAndLocalFileIdentifier(unityObject, out guid, out localId);

            QuickNavItem navItem = new QuickNavItem(unityObject, isProjectContext);

            return navItem;
        }

        public void AddToFavorites(QuickNavItem quickNavItem)
        {
            quickNavData.favorites.Add(quickNavItem);
            EditorUtility.SetDirty(quickNavData);
        }

        public void ToggleEditMode()
        {
            editModeEnabled = !editModeEnabled;
        }

        public bool IsEditModeEnabled() 
        { 
            return editModeEnabled;
        }

        public void AddSeparatorToFavorites()
        {
            QuickNavItem separator = QuickNavItem.CreateSeparator();

            quickNavData.favorites.Add(separator);

            EditorUtility.SetDirty(quickNavData);
        }

        public void ClampHistorySize()
        {
            int itemsMax = Mathf.Max(1, quickNavData.historyItemsMax);

            // ensure collection doesn't exceed max size
            if (GetHistoryList().Count >= itemsMax)
            {
                GetHistoryList().RemoveRange(itemsMax - 1, GetHistoryList().Count - itemsMax + 1);
            }
        }

        public void InsertHistoryItem(UnityEngine.Object unityObject)
        {
            // add the selected object to history
            // check if the object is null; would eg be the case of the scene object in the hierarchy
            if (unityObject == null)
                return;

            QuickNavItem navItem = CreateQuickNavItem(unityObject);

            // insert new items first
            GetHistoryList().Insert(0, navItem);
        }

        public SerializedProperty GetHistoryProperty()
        {
            return serializedHistory.FindProperty(nameof(QuickNavSession.history));
        }

        public SerializedProperty GetFavoritesProperty()
        {
            SerializedProperty property = serializedObject.FindProperty("favorites");
            return property;
        }

        public List<QuickNavItem> GetHistoryList()
        {
            return QuickNavSession.instance.history;
        }

        public List<QuickNavItem> GetFavoritesList()
        {
            return quickNavData.favorites;
        }

        public bool IsFavoritesItem(UnityEngine.Object unityObject)
        {
            return quickNavData.IsFavoritesItem(unityObject);
        }

        #region Selection related

        public void AddSelectedToFavorites()
        {
            AddToFavorites(Selection.objects);
        }

        /// <summary>
        /// Add to history if a single item got selected
        /// </summary>
        public void AddSelectedToHistory()
        {
            // single item selection / navigation
            if (Selection.objects.Length != 1)
                return;

            // ensure collection doesn't exceed max size
            ClampHistorySize();

            // add to history if a single item got selected
            UnityEngine.Object selectedUnityObject = Selection.objects[0];

            InsertHistoryItem(selectedUnityObject);
        }

        #endregion Selection related
    }
}