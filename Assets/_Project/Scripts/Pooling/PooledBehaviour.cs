using Dreamy.Core.Pooling;
using UnityEngine;

namespace Dreamy.Template.Pooling
{
    public abstract class PooledBehaviour : MonoBehaviour, IPoolCallbacks
    {
        public virtual void OnSpawn()
        {
        }

        public virtual void OnDespawn()
        {
        }
    }
}
