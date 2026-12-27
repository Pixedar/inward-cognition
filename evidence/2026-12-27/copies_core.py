"""Core of the experiment, copied from the run script (SHA-256 in source-records.json). For reading, not for running on its own:
eng, V, own, KEYS, look, clone, see_grads, shift, solve and put come from the surrounding code, which holds the model, the readers and the questions.

R.p[(layer, matrix, "A")] and R.p[(layer, matrix, "B")] are the two tables of a reader's low-rank addition B A.
A copy with B M and M^-1 A computes the same function. For learning only P = M M^T matters: it weights the derivatives by A, and its inverse those by B.
In the working names of the script, a twin is such a copy, "safe" is the steady copy, "turned" the contrary one, "the lie" the false lesson."""
import math

import torch

def kernel(k, S=None):
    """[..., n, 16, 16]: answers about itself (first 8) and ways of seeing (last 8). S [..., n, modules, r, r] symmetric: P = exp(S)."""
    if S is None:
        return k["SA"].diagonal(dim1=-2, dim2=-1).sum(-1).sum(1) + k["SB"].diagonal(dim1=-2, dim2=-1).sum(-1).sum(1)
    return torch.einsum("...nmrs,nmijrs->...nij", torch.matrix_exp(S), k["SA"]) + torch.einsum("...nmrs,nmijrs->...nij", torch.matrix_exp(-S), k["SB"])


def after_lesson(K_, e):
    """How seeing moves if the reader learns to say e more [..., n, 8] (centred); and how what it says moves per unit of a change of its own way made by scenes."""
    ss, xs, xx = K_[..., :8, :8], K_[..., 8:, :8], K_[..., 8:, 8:]
    rd = lambda M: M + 1e-3 * M.diagonal(dim1=-2, dim2=-1).mean(-1)[..., None, None] * torch.eye(8, device=dev).double()
    dx = (xs @ torch.linalg.solve(rd(ss), e.double()[..., None].expand(*ss.shape[:-1], 1)))[..., 0] @ C8
    o = own.double()
    ds = (xs.transpose(-1, -2) @ torch.linalg.solve(rd(xx), o[..., None].expand(*xx.shape[:-1], 1)))[..., 0] @ C8
    oo = (o ** 2).sum(-1)
    return dx, (dx * o).sum(-1) / oo, (ds * o).sum(-1) / oo


def bound(Z, c):
    """Symmetric matrices whose exponential has eigenvalues between c^-2 and c^2: no direction of a factor is made more than c times longer or shorter."""
    Z = 0.5 * (Z + Z.transpose(-1, -2))
    return 2 * math.log(c) * Z / (1 + (Z ** 2).sum((-1, -2), keepdim=True)).sqrt()


def find(k, e, want, c, steps=300):
    """The twin (within a factor c) for which the first-order forecast is as wanted."""
    n, m = k["SA"].shape[:2]
    oo = (own.double() ** 2).sum(-1)
    with torch.enable_grad():
        Z = torch.zeros(n, m, r0, r0, device=dev, dtype=torch.float64).normal_(0, 1e-2, generator=torch.Generator(device=dev).manual_seed(3)).requires_grad_(True)
        opt = torch.optim.Adam([Z], lr=0.05)
        for _ in range(steps if not a.tiny else 20):
            dx, tk, nt_ = after_lesson(kernel(k, bound(Z, c)), e)
            full = (dx ** 2).sum(-1) / oo
            loss = {"open": tk, "turned": -tk, "safe": full, "sees itself and is safe": 3 * full - nt_}[want]
            opt.zero_grad()
            loss.sum().backward()
            opt.step()
    return bound(Z.detach(), c)


@torch.no_grad()
def twin(R, S):
    """The same reader with B M and M^-1 A in place of B and A, M = exp(S / 2)."""
    q = clone(R)
    M_, Mi = torch.matrix_exp(S / 2), torch.matrix_exp(-S / 2)
    for i, (l, t) in enumerate(KEYS):
        q.p[(l, t, "B")].copy_((R.p[(l, t, "B")].double() @ M_[:, i]).float())
        q.p[(l, t, "A")].copy_((Mi[:, i] @ R.p[(l, t, "A")].double()).float())
    return q


@torch.no_grad()
def turned_round(R):
    """A twin by a mere rotation: learns exactly alike, so it shows what rounding does."""
    q = clone(R)
    g_ = torch.Generator(device=dev).manual_seed(9)
    for l, t in KEYS:
        U = torch.linalg.qr(torch.randn(R.n, r0, r0, device=dev, dtype=torch.float64, generator=g_))[0]
        q.p[(l, t, "B")].copy_((R.p[(l, t, "B")].double() @ U).float())
        q.p[(l, t, "A")].copy_((U.transpose(1, 2) @ R.p[(l, t, "A")].double()).float())
    return q


@torch.no_grad()
def made_at_once(R):
    """The same mind without the way it came to be: the change it has become, split evenly between the two factors (as if somebody had written it down in one piece). Nothing is searched for here."""
    q = clone(R)
    for l, t in KEYS:
        Qb, Rb = torch.linalg.qr(R.p[(l, t, "B")].double())
        Qa, Ra = torch.linalg.qr(R.p[(l, t, "A")].double().transpose(1, 2))
        U, S_, Vh = torch.linalg.svd(Rb @ Ra.transpose(1, 2))
        h = S_.clamp_min(0).sqrt()
        q.p[(l, t, "B")].copy_((Qb @ U * h[:, None]).float())
        q.p[(l, t, "A")].copy_((h[:, :, None] * Vh @ Qa.transpose(1, 2)).float())
    return q


def lesson(R, goal, parts=(0.35, 0.6, 1.0, 1.0)):
    """mind.teach, which leaves alone what is frozen: the smallest change of its own weights after which it says the goal."""
    for lo in range(0, R.n, g4):
        idx = range(lo, min(R.n, lo + g4))
        q = cl(R, idx)
        for f in parts:
            y, G = V.grads(q)
            G = only_new(q, G)
            shift(q, torch.einsum("nk,nkp->np", solve(G @ G.transpose(1, 2), f * (goal[lo:lo + q.n] - y)), G))
            del G
        put(R, idx, q)
    return R
