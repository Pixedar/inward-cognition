"""Original single-read residual return in portable tensor form (PyTorch).

The caller supplies normalized block inputs and the frozen model's projection
weights. This kernel has the same score, rotary-key, null and residual equations
as the original Qwen3-8B experiment's ReturnRoute.pack and ReturnRoute.inject.
It accepts either CPU or accelerator tensors. Running the module exercises the
equal-address swap symmetry on artificial inputs; it does not load a model.
"""
import math

import torch
from torch.nn import functional as F


def memory_keys(normalized_token_embeddings, key_projection, ranks):
    """Project with the first key head and rotate by position within each event."""
    keys = F.linear(normalized_token_embeddings, key_projection).float()
    half = keys.shape[-1] // 2
    if half * 2 != keys.shape[-1]:
        raise ValueError("The rotary key width must be even.")
    frequencies = 10000.0 ** (-torch.arange(half, device=keys.device) / half)
    angles = ranks[:, None] * frequencies
    left, right = keys.chunk(2, dim=-1)
    rotated = torch.cat((left * angles.cos() - right * angles.sin(),
                         right * angles.cos() + left * angles.sin()), dim=-1)
    return F.normalize(rotated, dim=-1)


def return_read(hidden, normalized_hidden, query_projection, keys, values, scale, gate, null):
    """Read completed encounters into block output h. Return h and non-null weights."""
    if len(keys) == 0:
        return hidden, hidden.new_empty((*hidden.shape[:-1], 0))
    query = F.normalize(F.linear(normalized_hidden, query_projection).float(), dim=-1)
    scores = 4 * (query @ keys.T)
    empty = null.expand(*scores.shape[:-1], 1) + math.log(len(keys))
    weights = torch.cat((scores, empty), dim=-1).softmax(-1)[..., :-1]
    recalled = weights @ F.normalize(values.float(), dim=-1)
    strength = scale * torch.sigmoid(query @ gate)
    delta = strength[..., None] * hidden.detach().float().norm(dim=-1, keepdim=True) * recalled
    return hidden + delta.to(hidden.dtype), weights


def symmetry_check():
    # Deterministic two-encounter example, each with a one-position acknowledgement.
    query = torch.tensor([[1., 0.]])
    positions = torch.tensor([0, 0])
    projection = torch.eye(2)
    same_words = torch.tensor([[1., 0.], [1., 0.]])
    opposite_words = torch.tensor([[1., 0.], [-1., 0.]])
    values = torch.tensor([[0., 1.], [0., -1.]])
    scale, gate, null = torch.tensor(.12), torch.zeros(2), torch.tensor(0.)
    for condition, words in (("matching keys", same_words), ("distinct keys", opposite_words)):
        keys = memory_keys(words, projection, positions)
        original, weights = return_read(query, query, projection, keys, values, scale, gate, null)
        swapped, _ = return_read(query, query, projection, keys, values.flip(0), scale, gate, null)
        change = (original - swapped).norm().item()
        assert (change == 0) == (condition == "matching keys")
        print(f"{condition}: slot weights {weights.tolist()[0]}, swap displacement {change:.6f}")


if __name__ == "__main__":
    symmetry_check()

