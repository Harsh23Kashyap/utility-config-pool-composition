"""OUP, UP and the naive Hoeffding procedure over a fixed runtime table.

Written from the descriptions in Graham and Leyton-Brown, ICLR 2025 (arXiv 2405.18246 v3):
Algorithm 1 (OUP), the UP procedure it is compared against, and Section 5 (utilities, naive baseline).
Every run is a lookup; total time is simulated CPU seconds.
"""
import math
import pickle

import numpy as np

DAY_S = 86400.0
# Confidence-width constant and log base as used for the published figures (the paper text writes 11 and log).
ALPHA_CONST = 4 * 2.705808


class _NumpyOnly(pickle.Unpickler):
    """The minisat file references only numpy dtype and numpy scalar; refuse anything else."""

    ALLOWED = {("numpy", "dtype"), ("numpy.core.multiarray", "scalar"), ("numpy._core.multiarray", "scalar")}

    def find_class(self, module, name):
        if (module, name) not in self.ALLOWED:
            raise pickle.UnpicklingError(f"blocked global {module}.{name}")
        if module == "numpy":
            return np.dtype
        return np._core.multiarray.scalar


def load_minisat(path, cap=900.0):
    with open(path, "rb") as f:
        data = _NumpyOnly(f).load()
    return np.array([[min(float(t), cap) for t in data[i]] for i in sorted(data.keys())], dtype=np.float64)


def u_ll(t, k0=60.0, a=1.0):
    t = np.asarray(t, dtype=np.float64)
    return np.where(t < k0, 1 - 0.5 * (t / k0) ** a, 0.5 * (k0 / np.maximum(t, 1e-300)) ** a)


def u_unif(t, k0=60.0):
    t = np.asarray(t, dtype=np.float64)
    return np.where(t < k0, 1 - t / k0, 0.0)


UTILITIES = {"ll": u_ll, "unif": u_unif}


class Env:
    def __init__(self, runtimes, max_cap):
        self.R = runtimes
        self.max_cap = max_cap
        self.reset()

    @property
    def n(self):
        return self.R.shape[0]

    @property
    def M(self):
        return self.R.shape[1]

    def reset(self):
        self.done = np.zeros(self.R.shape, dtype=bool)
        self.times = np.zeros(self.n)

    def run(self, i, js, k):
        """Run configuration i on instances js at captime k; charge time only for runs not already completed."""
        assert k <= self.max_cap
        t = self.R[i, js]
        new = ~self.done[i, js]
        fin = t < k
        self.times[i] += np.sum(np.where(fin, t, k)[new])
        self.done[i, np.asarray(js)[new & fin]] = True
        return np.minimum(t, k)

    def total_days(self):
        return float(self.times.sum()) / DAY_S


def alpha(m, k, n, delta):
    if m == 0:
        return 1.0
    return min(math.sqrt(math.log(ALPHA_CONST * n * m * m * (math.log2(k) + 1) ** 2 / delta) / (2 * m)), 1.0)


def _double(u, k, alpha_i, F):
    return 2 * alpha_i <= float(u(k)) * (1 - F)


def oup(env, u, delta, eps_min, k0=1.0, log_every=500):
    n = env.n
    F = np.zeros(n); U = np.zeros(n); UCB = np.ones(n); LCB = np.zeros(n)
    m = np.zeros(n, dtype=np.int64); k = np.full(n, k0); al = np.ones(n)
    alive = np.ones(n, dtype=bool)
    eps_star, r = 1.0, 0
    trace = []
    while eps_star > eps_min:
        i = int(np.argmax(UCB))
        m[i] += 1
        if m[i] > env.M:
            raise IndexError("OUP ran out of instances")
        if _double(u, k[i], al[i], F[i]):
            k[i] *= 2
            rt = env.run(i, np.arange(m[i]), k[i])
            F[i] = np.mean(rt < k[i]); U[i] = np.mean(u(rt))
        else:
            rt = env.run(i, np.array([m[i] - 1]), k[i])[0]
            F[i] = ((m[i] - 1) * F[i] + (rt < k[i])) / m[i]
            U[i] = ((m[i] - 1) * U[i] + float(u(rt))) / m[i]
        al[i] = alpha(m[i], k[i], n, delta)
        uk = float(u(k[i]))
        UCB[i] = min(U[i] + (1 - uk) * al[i], UCB[i])
        LCB[i] = max(U[i] - al[i] - uk * (1 - F[i]), LCB[i])
        best = int(np.argmax(LCB))
        drop = alive & (UCB < LCB[best])
        alive &= ~drop
        UCB[drop] = -np.inf; LCB[drop] = -np.inf
        eps_star = float(UCB.max() - LCB[best])
        if r % log_every == 0:
            trace.append((env.total_days(), eps_star))
        r += 1
    trace.append((env.total_days(), eps_star))
    return {"best": int(np.argmax(LCB)), "trace": trace, "times": env.times.copy()}


def up(env, u, delta, eps_min, k0=1.0):
    n = env.n
    F = np.zeros(n); U = np.zeros(n); UCB = np.ones(n); LCB = np.zeros(n)
    k = np.full(n, k0); alive = np.ones(n, dtype=bool)
    eps_star, m, best = 1.0, 0, 0
    trace = []
    while alive.sum() > 1 and eps_star > eps_min:
        m += 1
        if m >= env.M:
            raise IndexError("UP ran out of instances")
        for i in np.flatnonzero(alive):
            a = alpha(m, k[i], n, delta)
            if _double(u, k[i], a, F[i]):
                k[i] *= 2
                rt = env.run(i, np.arange(m), k[i])
                F[i] = np.mean(rt < k[i]); U[i] = np.mean(u(rt))
            else:
                rt = env.run(i, np.array([m - 1]), k[i])[0]
                F[i] = ((m - 1) * F[i] + (rt < k[i])) / m
                U[i] = ((m - 1) * U[i] + float(u(rt))) / m
            uk = float(u(k[i]))
            UCB[i] = min(U[i] + (1 - uk) * a, UCB[i])
            LCB[i] = max(U[i] - a - uk * (1 - F[i]), LCB[i])
        best = int(np.argmax(LCB))
        drop = alive & (UCB < LCB[best])
        alive &= ~drop
        UCB[drop] = -np.inf; LCB[drop] = -np.inf
        eps_star = float(UCB.max() - LCB[best])
        trace.append((env.total_days(), eps_star))
    return {"best": best, "trace": trace, "times": env.times.copy()}


def naive(env, u, eps, delta, k):
    uk = float(u(k))
    if uk >= eps:
        return None
    n = env.n
    m = int(2 * math.log(2 * n / delta) / (eps - uk) ** 2) + 1
    if m >= env.M:
        return None
    js = np.arange(m)
    means = [float(np.mean(u(env.run(i, js, k)))) for i in range(n)]
    return {"best": int(np.argmax(means)), "m": m, "days": env.total_days()}


def time_to_eps(trace, eps):
    """First recorded total time (CPU days) at which the guaranteed epsilon is at or below eps."""
    for days, e in trace:
        if e <= eps:
            return days
    return None


def shuffled(R, seed):
    rng = np.random.RandomState(seed)
    R = R[:, rng.permutation(R.shape[1])]
    return R[rng.permutation(R.shape[0]), :]
