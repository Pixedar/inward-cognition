"""Same function, different learning, in one second and without a language model (needs only NumPy).

A small linear network computes y = B A x. Three copies compute exactly the same function:
  the network itself, one whose two tables were stretched against each other, and one whose tables were only rotated.
All get the same lesson: one step of ordinary gradient descent on both tables, towards the same targets."""
import numpy as np

rng = np.random.default_rng(0)
B, A = rng.normal(size=(6, 4)), rng.normal(size=(4, 7))
x, wanted = rng.normal(size=(50, 7)), rng.normal(size=(50, 6))
stretch = np.diag([3.0, 1.0, 1.0, 1 / 3.0])
rotation = np.linalg.qr(rng.normal(size=(4, 4)))[0]


def answers(net):
    b, a = net
    return x @ (b @ a).T


def lesson(net, step=0.01):
    b, a = net
    g = (answers(net) - wanted).T @ x / len(x)
    return b - step * g @ a.T, a - step * b.T @ g


net = (B, A)
copies = {'stretched copy': (B @ stretch, np.linalg.inv(stretch) @ A), 'rotated copy': (B @ rotation, rotation.T @ A)}
moved = np.abs(answers(lesson(net)) - answers(net)).max()
print(f'the lesson moves the answers of the network by up to {moved:.3f}')
for name, copy in copies.items():
    before = np.abs(answers(copy) - answers(net)).max()
    after = np.abs(answers(lesson(copy)) - answers(lesson(net))).max()
    print(f'{name}: answers differ by {before:.1e} before the lesson and by {after:.1e} after it')
    assert before < 1e-12
    assert after > 0.1 * moved if name == 'stretched copy' else after < 1e-12
