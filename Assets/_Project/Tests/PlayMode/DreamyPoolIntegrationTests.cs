using System.Collections;
using System.Reflection;
using Dreamy.Core;
using Dreamy.Core.Pooling;
using Dreamy.Template.Pooling;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.TestTools;

namespace Dreamy.Template.Tests
{
    public sealed class TemplatePoolProbe : PooledBehaviour
    {
        public int SpawnCount;
        public int ReturnCount;
        public override void OnSpawn() => SpawnCount++;
        public override void OnDespawn() => ReturnCount++;
    }

    public sealed class DreamyPoolIntegrationTests
    {
        [UnityTest]
        public IEnumerator InstallerSharesPoolAndReturnsOnlyCurrentLease()
        {
            var root = new GameObject("Pool installer fixture");
            root.SetActive(false);
            var installer = root.AddComponent<GameInstaller>();
            var prefab = new GameObject("Pool prefab");
            prefab.AddComponent<TemplatePoolProbe>();
            const BindingFlags flags = BindingFlags.Instance | BindingFlags.NonPublic;
            GameObject clone = null;
            try
            {
                typeof(GameInstaller).GetMethod("InstallPool", flags).Invoke(installer, null);
                var pool = ServiceLocator.Get<IPoolService>();
                var leases = ServiceLocator.Get<ILeasePool>();
                Assert.AreSame(pool, leases);
                pool.Preload(prefab, 1, 1);
                Assert.True(leases.TryRent(prefab, default, null, out var first));
                clone = first.Instance;
                var probe = clone.GetComponent<TemplatePoolProbe>();
                Assert.True(first.TryReturn());
                Assert.AreSame(clone, pool.Spawn(prefab));
                Assert.False(first.TryReturn());
                Assert.AreEqual(2, probe.SpawnCount);
                Assert.AreEqual(1, probe.ReturnCount);
                pool.Despawn(clone, 0.01f);
                yield return new WaitForSeconds(0.05f);
                Assert.AreEqual(2, probe.ReturnCount);
                Assert.False(clone.activeSelf);
            }
            finally
            {
                typeof(GameInstaller).GetMethod("TearDownServices", flags).Invoke(installer, null);
                Object.Destroy(root);
                Object.Destroy(prefab);
            }
            yield return null;
            Assert.True(clone == null);
        }
    }
}
