"""Draw the three conceptual diagrams used in the README and the figure guide.

They illustrate ideas from the study pages. They are not measurements.
Run from any directory with Python 3 and Matplotlib installed.
"""
from pathlib import Path
import textwrap

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Polygon
from matplotlib.path import Path as Route


HERE = Path(__file__).resolve().parent
INK, TEAL, RUST = '#182d32', '#006957', '#9d401d'
PAPER, RULE, MUTED, PANEL, QWEN = '#fbfaf6', '#d2d8d1', '#5b6969', '#f1f2ec', '#e3eee9'
DASH = (0, (4, 3))
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 12, 'text.color': INK,
                     'svg.fonttype': 'none'})

LOOP_TITLE = 'A loop that looks inward'
LOOP_SUB = 'A friend goes quiet. You were criticized a moment ago.'
LOOP_STEPS = [
    ('A history shapes what something means', 'The pause sounds like disapproval.'),
    ('Seeing your own part in it', 'You notice it sounds that way because you were just criticized.'),
    ('Acting on what you see', 'You listen differently the next time a friend goes quiet.'),
]
LOOP_RETURN = '…which changes what the next silence means'

# The same loop told with the article's opening example.
DOOR_SUB = 'A neighbor slams a door just after an argument.'
DOOR_STEPS = [
    ('A history shapes what something means', 'The slam sounds like a rebuff.'),
    ('Seeing your own part in it', 'You notice why the rebuff came so readily to mind.'),
    ('Acting on what you see', 'You go and look at the latch.'),
]
DOOR_RETURN = '…which changes the evidence for your next interpretation'

TWO_TITLE = 'Two ways to turn an instrument inward'
TWO_SUB = ('Both can act on the same layers of Qwen. What differs is who interprets the measurement '
           'and who decides what to do.')
LEFT = ('An external reader', 'a robot whose terrain is Qwen’s activity',
        'It learns where its attention goes. Its measurements never become words that anything interprets.')
RIGHT = ('Qwen with inward tools', 'an assistant whose tools point at itself',
         'The measurement returns as words, and Qwen interprets them before it acts.')

STORY_TITLE = 'A correction that misses the narrator'
STORY_SUB = ('Qwen read: Ben taught Anna to replace a cracked spring. It was then asked to say what had happened, '
             'from a compressed reading of its own activity.')
STORY_STEPS = [
    ('It narrates its own activity', '“Anna taught Ben to replace a bicycle chain.”', RUST),
    ('An edit inside Qwen; the words stay', 'Asked who could supervise, it now picks Ben, not Anna.', TEAL),
    ('It narrates again', '“Anna taught Ben to replace a bicycle chain.” Word for word.', RUST),
]
STORY_FOOT = 'The correction reached Qwen’s answers, not its own account of what happened.'


def render(name, width, draw):
    """Draw once on a tall page to find the lowest mark, then again at the height the content needs."""
    probe = plt.figure(figsize=(width, 30))
    ax = probe.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, width), ylim=(0, 30))
    low = draw(ax, 30)
    plt.close(probe)
    height = 30 - low + .3
    fig = plt.figure(figsize=(width, height), facecolor=PAPER)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, width), ylim=(0, height))
    ax.axis('off')
    draw(ax, height)
    fig.savefig(HERE / (name + '.png'), dpi=180, facecolor=fig.get_facecolor())
    plt.close(fig)


def lines(ax, x, y, text, wrap, size, lead, **kw):
    """Write wrapped text downward from y; return the y below the last line, in inches."""
    for part in text.split('\n'):
        for line in textwrap.wrap(part, wrap):
            ax.text(x, y, line, size=size, va='top', **kw)
            y -= lead
    return y


def heading(ax, x, top, title, subtitle, wrap):
    y = lines(ax, x, top, title, 40, 19, .36, weight='bold')
    return lines(ax, x, y - .1, subtitle, wrap, 11.5, .22)


def arrow(ax, a, b, color=MUTED, ls='-', rad=0.0, lw=1.4):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=13, color=color, lw=lw,
                                 linestyle=ls, connectionstyle=f'arc3,rad={rad}', shrinkA=0, shrinkB=0))


def disc(ax, x, y, n):
    ax.add_patch(Circle((x, y), .15, color=INK, lw=0, zorder=3))
    ax.text(x, y, str(n), color=PAPER, size=11, weight='bold', ha='center', va='center', zorder=4)


# Icons: small line drawings that name a box's kind at a glance.

def icon_layers(ax, cx, cy, s=.26):
    for k in range(3):
        y = cy - s * .42 + k * s * .3
        ax.add_patch(Polygon([(cx - s * .5, y), (cx + s * .25, y), (cx + s * .5, y + s * .16),
                              (cx - s * .25, y + s * .16)], closed=True, fc=PAPER, ec=TEAL, lw=1.3, zorder=5))


def icon_robot(ax, cx, cy, s=.26):
    ax.plot([cx, cx], [cy + s * .3, cy + s * .5], color=MUTED, lw=1.3, zorder=5)
    ax.add_patch(Circle((cx, cy + s * .55), s * .07, color=MUTED, zorder=5))
    for side in (-1, 1):
        ax.add_patch(FancyBboxPatch((cx + side * s * .52 - s * .05, cy - s * .1), s * .1, s * .2,
                                    boxstyle='round,pad=0,rounding_size=.01', fc=MUTED, ec=MUTED, zorder=5))
    ax.add_patch(FancyBboxPatch((cx - s * .45, cy - s * .32), s * .9, s * .62,
                                boxstyle='round,pad=0,rounding_size=.04', fc=PAPER, ec=MUTED, lw=1.3, zorder=6))
    for side in (-1, 1):
        ax.add_patch(Circle((cx + side * s * .2, cy + s * .04), s * .07, color=INK, zorder=7))
    ax.plot([cx - s * .16, cx + s * .16], [cy - s * .17, cy - s * .17], color=INK, lw=1.1, zorder=7)


def icon_lens(ax, cx, cy, s=.26):
    ax.plot([cx + s * .07, cx + s * .42], [cy - s * .07, cy - s * .42], color=MUTED, lw=2.2,
            solid_capstyle='round', zorder=5)
    ax.add_patch(Circle((cx - s * .1, cy + s * .1), s * .27, fc=PAPER, ec=MUTED, lw=1.5, zorder=6))


def icon_words(ax, cx, cy, s=.26):
    ax.add_patch(Polygon([(cx - s * .28, cy - s * .2), (cx - s * .42, cy - s * .45), (cx - s * .05, cy - s * .2)],
                         closed=True, fc=PAPER, ec=TEAL, lw=1.3, zorder=5))
    ax.add_patch(FancyBboxPatch((cx - s * .5, cy - s * .22), s, s * .62, boxstyle='round,pad=0,rounding_size=.05',
                                fc=PAPER, ec=TEAL, lw=1.3, zorder=6))
    ax.plot([cx - s * .32, cx + s * .32], [cy + s * .2, cy + s * .2], color=TEAL, lw=1.1, zorder=7)
    ax.plot([cx - s * .32, cx + s * .12], [cy + s * .02, cy + s * .02], color=TEAL, lw=1.1, zorder=7)


def box(ax, x, y, w, h, title, edge, face, icon, note=None):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0,rounding_size=.08', ec=edge, fc=face, lw=1.5))
    icon(ax, x + .28, y + h / 2)
    tx = x + .56
    if note is None:
        ax.text(tx, y + h / 2, title, size=10.5, ha='left', va='center', weight='bold')
    else:
        ax.text(tx, y + h * .66, title, size=10.5, ha='left', va='center', weight='bold')
        ax.text(tx, y + h * .3, note, size=9, ha='left', va='center', style='italic')


def label(ax, x, y, text, ha):
    ax.text(x, y, text, size=9.5, ha=ha, va='center', color=MUTED, linespacing=1.25)


def external_reader(ax, x, y):
    """The external reader's loop in a 3.3 x 2.75 inch area whose lower left is (x, y)."""
    box(ax, x + .35, y, 2.6, .5, 'Qwen’s middle layers', TEAL, QWEN, icon_layers)
    box(ax, x + .35, y + 1.4, 2.6, .5, 'Added reader network', MUTED, PAPER, icon_robot)
    arrow(ax, (x + .95, y + .52), (x + .95, y + 1.38))
    label(ax, x + .85, y + .95, 'measures\nactivity', 'right')
    arrow(ax, (x + 2.68, y + 1.38), (x + 2.68, y + .52))
    label(ax, x + 2.58, y + .95, 'in live runs,\nwrites into an\nearlier layer', 'right')
    top = y + 2.22
    corners = [(x + 2.35, y + 1.92), (x + 2.35, top), (x + 1.3, top), (x + 1.3, y + 1.92)]
    ax.add_patch(FancyArrowPatch(path=Route(corners, [Route.MOVETO] + [Route.LINETO] * 3), arrowstyle='-|>',
                                 mutation_scale=13, color=MUTED, lw=1.4, joinstyle='miter'))
    ax.text(x + 1.82, top + .08, 'its forecast of its own attention\nsteers its next look', size=9.5,
            ha='center', va='bottom', color=MUTED, linespacing=1.25)


def inward_tools(ax, x, y):
    """Qwen's loop through words in a 3.3 x 2.75 inch area whose lower left is (x, y)."""
    box(ax, x + .35, y, 2.6, .5, 'Qwen’s middle layers', TEAL, QWEN, icon_layers)
    box(ax, x + .02, y + .78, 1.72, .66, 'Instrument', MUTED, PAPER, icon_lens, 'e.g. Jacobian lens')
    box(ax, x + .35, y + 1.78, 2.6, .72, 'Qwen reads the words', TEAL, QWEN, icon_words, '“curious” · “strangers”')
    arrow(ax, (x + .67, y + .52), (x + .67, y + .76))
    arrow(ax, (x + .67, y + 1.46), (x + .67, y + 1.76))
    label(ax, x + .77, y + 1.61, 'returns words', 'left')
    arrow(ax, (x + 2.8, y + 1.76), (x + 2.8, y + .52))
    label(ax, x + 2.72, y + 1.1, 'calls a tool:\nsteer, watch,\nlink concepts', 'right')


def panel(ax, x, top, w, content, diagram):
    """Draw a panel's text and diagram; return the lowest y of its text."""
    title, subtitle, foot = content
    ax.text(x + .22, top - .2, title, size=13, weight='bold', va='top')
    ax.text(x + .22, top - .52, subtitle, size=10.5, va='top', color=MUTED, style='italic')
    base = top - 1.0 - 2.75
    diagram(ax, x + (w - 3.3) / 2, base)
    return lines(ax, x + .22, base - .22, foot, int(w * 11.4), 10.5, .2) - .1


def backing(ax, x, top, w, low):
    ax.add_patch(FancyBboxPatch((x, low), w, top - low, boxstyle='round,pad=0,rounding_size=.1', ec=RULE,
                                fc=PANEL, lw=1, zorder=0))


def two_ways(ax, h):
    top = heading(ax, .44, h - .3, TWO_TITLE, TWO_SUB, 80) - .25
    low = min(panel(ax, .44, top, 3.45, LEFT, external_reader),
              panel(ax, 4.12, top, 3.45, RIGHT, inward_tools))
    for x in (.44, 4.12):
        backing(ax, x, top, 3.45, low)
    return low


def two_ways_phone(ax, h):
    top = heading(ax, .3, h - .25, 'Two ways to turn an\ninstrument inward', TWO_SUB, 44) - .25
    low = panel(ax, .3, top, 3.9, LEFT, external_reader)
    backing(ax, .3, top, 3.9, low)
    top = low - .25
    low = panel(ax, .3, top, 3.9, RIGHT, inward_tools)
    backing(ax, .3, top, 3.9, low)
    return low


def card(ax, x, top, w, n, title, example, wrap_title, wrap_example, colour=INK):
    """A numbered step card; returns its bottom y."""
    disc(ax, x + .32, top - .32, n)
    y = lines(ax, x + .6, top - .2, title, wrap_title, 11.5, .22, weight='bold')
    y = lines(ax, x + .6, y - .1, example, wrap_example, 10.5, .2, style='italic', color=colour) - .2
    return y


def inward_loop(ax, h, sub=LOOP_SUB, steps=LOOP_STEPS, back=LOOP_RETURN):
    top = heading(ax, .44, h - .3, LOOP_TITLE, sub, 80) - .35
    xs, w = [.44, 2.94, 5.44], 2.18
    bottoms = [card(ax, x, top, w, i + 1, t, e, 16, 21) for i, (x, (t, e)) in enumerate(zip(xs, steps))]
    low = min(bottoms)
    for x in xs:
        ax.add_patch(FancyBboxPatch((x, low), w, top - low, boxstyle='round,pad=0,rounding_size=.1', ec=RULE,
                                    fc=PANEL, lw=1, zorder=0))
    mid = top - .32
    for i in range(2):
        arrow(ax, (xs[i] + w + .04, mid), (xs[i + 1] - .04, mid))
    floor = low - .42
    ax.plot([xs[2] + w / 2, xs[2] + w / 2, xs[0] + w / 2], [low - .02, floor, floor], color=INK, lw=1.3,
            linestyle=DASH, solid_joinstyle='miter')
    arrow(ax, (xs[0] + w / 2, floor), (xs[0] + w / 2, low - .04), color=INK, ls=DASH, lw=1.3)
    ax.text(4.0, floor - .14, back, size=11, ha='center', va='top', style='italic')
    return floor - .5


def inward_loop_phone(ax, h, sub=LOOP_SUB, steps=LOOP_STEPS, back=LOOP_RETURN):
    top = heading(ax, .3, h - .25, 'A loop that\nlooks inward', sub, 44) - .35
    x, w = .62, 3.6
    first = top - .32
    for i, (t, e) in enumerate(steps):
        low = card(ax, x, top, w, i + 1, t, e, 30, 38)
        ax.add_patch(FancyBboxPatch((x, low), w, top - low, boxstyle='round,pad=0,rounding_size=.1', ec=RULE,
                                    fc=PANEL, lw=1, zorder=0))
        if i < 2:
            arrow(ax, (x + .32, low - .04), (x + .32, low - .36))
            top = low - .4
    bottom = low - .25
    ax.plot([x + .32, .22, .22], [bottom, bottom, first], color=INK, lw=1.3, linestyle=DASH)
    ax.plot([x + .32, x + .32], [low - .02, bottom], color=INK, lw=1.3, linestyle=DASH)
    arrow(ax, (.22, first), (x - .04, first), color=INK, ls=DASH, lw=1.3)
    return lines(ax, .3, bottom - .18, back, 44, 10.5, .21, style='italic')


def correction_story(ax, h):
    top = heading(ax, .44, h - .3, STORY_TITLE, STORY_SUB, 80) - .35
    xs, w = [.44, 2.94, 5.44], 2.18
    low = min(card(ax, x, top, w, i + 1, t, e, 16, 21, colour)
              for i, (x, (t, e, colour)) in enumerate(zip(xs, STORY_STEPS)))
    for x in xs:
        ax.add_patch(FancyBboxPatch((x, low), w, top - low, boxstyle='round,pad=0,rounding_size=.1', ec=RULE,
                                    fc=PANEL, lw=1, zorder=0))
    for i in range(2):
        arrow(ax, (xs[i] + w + .04, top - .32), (xs[i + 1] - .04, top - .32))
    return lines(ax, .44, low - .25, STORY_FOOT, 90, 11, .22, style='italic') - .1


def correction_story_phone(ax, h):
    top = heading(ax, .3, h - .25, 'A correction that\nmisses the narrator', STORY_SUB, 44) - .35
    x, w = .3, 3.9
    for i, (t, e, colour) in enumerate(STORY_STEPS):
        low = card(ax, x, top, w, i + 1, t, e, 30, 38, colour)
        ax.add_patch(FancyBboxPatch((x, low), w, top - low, boxstyle='round,pad=0,rounding_size=.1', ec=RULE,
                                    fc=PANEL, lw=1, zorder=0))
        if i < 2:
            arrow(ax, (x + .32, low - .04), (x + .32, low - .36))
            top = low - .4
    return lines(ax, .3, low - .25, STORY_FOOT, 44, 10.5, .21, style='italic') - .1


if __name__ == '__main__':
    render('inward-loop', 8.0, inward_loop)
    render('inward-loop-phone', 4.5, inward_loop_phone)
    render('inward-loop-door', 8.0, lambda ax, h: inward_loop(ax, h, DOOR_SUB, DOOR_STEPS, DOOR_RETURN))
    render('inward-loop-door-phone', 4.5, lambda ax, h: inward_loop_phone(ax, h, DOOR_SUB, DOOR_STEPS, DOOR_RETURN))
    render('two-ways', 8.0, two_ways)
    render('two-ways-phone', 4.5, two_ways_phone)
    render('correction-story', 8.0, correction_story)
    render('correction-story-phone', 4.5, correction_story_phone)
