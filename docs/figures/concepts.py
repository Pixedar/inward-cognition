"""Draw the conceptual diagrams used in the README, the article and the figure guide.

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

# The rehearsal fork (docs/studies/shared-words.md; data/rehearsal.jsonl and data/prefix.jsonl, pair 3_1_rewrite_rehearsal).
SAME_TITLE = 'Same words, different past'
SAME_SUB = ('Qwen read the same rehearsal scene carrying one of two histories: earlier encounters kept as saved internal '
            'activity, not as text. Both times it wrote the same opening. Then the next word differed.')
SAME_TEXT = '“The faint rattle from the wings, heard during the singer’s pause on the same note, might signify a …”'
SAME_ENDS = [('History A', '…a metronome.', TEAL, 'metronome'),
             ('History B', '…a cymbal crash or a small percussion instrument being struck.', RUST, 'cymbal')]
SAME_FOOT = ('The two words were nearly tied, so a small difference in the past could decide between them. In the opposite '
             'direction, only exchanging every position switched the word.')
LIGHT = {TEAL: '#d6e9e2', RUST: '#f1dcd2'}

# The article's opening: the motivating loop (a question) beside what one experiment already shows.
LENS_TITLE = 'How self-observation changes the way a model interprets the world'
LENS_SUB = 'Could what a model discovers about its own way of seeing become part of how it sees, inward and outward?'
LENS_LEFT = 'The loop in question'
LENS_RIGHT = 'What one experiment shows'
LENS_QUOTE = '“The faint rattle from the wings … might signify a …”'
LENS_FOOT = ('Two histories, carried as internal activity rather than words, leaned the same opening toward '
             'different meanings.')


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


def activity_row(ax, x, y, cell, scene, colours, word, word_colour, chip_below=False):
    """One history's activity: a block for the scene text, 23 cells for the shared tokens, then the next word.
    colours[i] is the history whose activity fills position i (0 = scene, 1..23 = tokens). Returns the right edge."""
    h, gap = .26, cell * .18
    ax.add_patch(FancyBboxPatch((x, y), scene, h, boxstyle='round,pad=0,rounding_size=.04', fc=LIGHT[colours[0]],
                                ec=colours[0], lw=1))
    ax.text(x + scene / 2, y + h / 2, 'scene', size=9, ha='center', va='center', color=colours[0])
    cx = x + scene + cell * .6
    for k in range(23):
        if k == 22:
            cx += cell * .45  # the last position stands slightly apart
        c = colours[k + 1]
        ax.add_patch(FancyBboxPatch((cx, y), cell - gap, h, boxstyle='round,pad=0,rounding_size=.025', fc=LIGHT[c],
                                    ec=c, lw=.9))
        cx += cell
    w = .34 + len(word) * .088
    if chip_below:
        last = cx - cell + (cell - gap) / 2
        arrow(ax, (last, y - .02), (last, y - .2))
        bx, by = last - w + .12, y - .56
    else:
        arrow(ax, (cx + .04, y + h / 2), (cx + .3, y + h / 2))
        bx, by = cx + .34, y - .03
    ax.add_patch(FancyBboxPatch((bx, by), w, h + .06, boxstyle='round,pad=0,rounding_size=.06', fc=PAPER,
                                ec=word_colour, lw=1.5))
    ax.text(bx + w / 2, by + (h + .06) / 2, word, size=10, weight='bold', ha='center', va='center', color=word_colour)
    return by


def same_words_panels(ax, x, top, w, wrap, chips_side_by_side, cell, scene, label_above, quote_wrap):
    """The three panels of the rehearsal figure; returns the lowest y."""
    # 1. What anyone reading the text sees.
    ax.text(x + .22, top - .2, 'What the text shows', size=12.5, weight='bold', va='top')
    y = lines(ax, x + .42, top - .66, SAME_TEXT, quote_wrap, 11.5, .24, style='italic')
    box_low = y - .3
    ax.add_patch(FancyBboxPatch((x + .22, box_low), w - .44, top - .5 - box_low, boxstyle='round,pad=0,rounding_size=.08',
                                fc=PAPER, ec=RULE, lw=1.2, zorder=1))
    ax.text(x + w - .36, box_low + .1, 'the same 23 tokens after both histories', size=9.5, ha='right', va='bottom',
            color=MUTED, zorder=2)
    chip_top = box_low - (.34 if chips_side_by_side else .22)
    lows = []
    for i, (name, ending, colour, _) in enumerate(SAME_ENDS):
        if chips_side_by_side:
            cw = (w - .64) / 2
            cx, ctop = x + .22 + i * (cw + .2), chip_top
        else:
            cw = w - .44
            cx, ctop = x + .22, chip_top if i == 0 else lows[-1][3] - .2
        yy = lines(ax, cx + .2, ctop - .14, name + ' continues', 60, 10.5, .21, weight='bold', color=colour)
        yy = lines(ax, cx + .2, yy - .04, ending, int(cw * 12.5), 10.5, .2, style='italic')
        lows.append((cx, ctop, cw, yy - .14, colour))
        if chips_side_by_side:
            arrow(ax, (cx + cw / 2, box_low - .02), (cx + cw / 2, ctop + .02), color=colour)
    common = min(c[3] for c in lows)
    for cx, ctop, cw, own, colour in lows:
        low = common if chips_side_by_side else own
        ax.add_patch(FancyBboxPatch((cx, low), cw, ctop - low, boxstyle='round,pad=0,rounding_size=.07', fc=PAPER,
                                    ec=colour, lw=1.4, zorder=1))
    low = min(c[3] for c in lows) - .22
    backing(ax, x, top, w, low)

    # 2. What the text does not show.
    top = low - .2
    ax.text(x + .22, top - .2, 'What the text does not show', size=12.5, weight='bold', va='top')
    y = lines(ax, x + .22, top - .52, 'Internal activity at one intermediate layer, one cell per position '
              '(schematic, not values)', wrap + 6, 10, .2, style='italic', color=MUTED)
    rows_x = x + (1.2 if not label_above else .25)
    tokens_x = rows_x + scene + cell * .6
    span_end = tokens_x + 23 * cell + cell * .45
    yb = y - .16
    ax.plot([tokens_x, tokens_x, span_end - cell * .18, span_end - cell * .18], [yb - .07, yb, yb, yb - .07],
            color=MUTED, lw=.9)
    ax.text((tokens_x + span_end) / 2, yb + .05, 'the same 23 words', size=10, ha='center', va='bottom', color=MUTED)
    y = yb - .2
    for name, _, colour, word in SAME_ENDS:
        if label_above:
            ax.text(rows_x, y, name, size=10.5, weight='bold', color=colour, va='top')
            y -= .26
            row_y = y - .26
        else:
            row_y = y - .26
            ax.text(x + .22, row_y + .13, name, size=10.5, weight='bold', color=colour, va='center')
        bottom = activity_row(ax, rows_x, row_y, cell, scene, [colour] * 24, word, colour, label_above)
        y = min(row_y, bottom) - .2
    low = y - .1
    backing(ax, x, top, w, low)

    # 3. The exchange, with every word held fixed.
    top = low - .2
    title = 'Exchanging the activity, words unchanged' if chips_side_by_side else 'Exchanging the activity,\nwords unchanged'
    ax.text(x + .22, top - .2, title, size=12.5, weight='bold', va='top', linespacing=1.3)
    y = lines(ax, x + .22, top - (.52 if chips_side_by_side else .8), 'History A again, with the activity before its last word taken from History B',
              wrap + 6, 10, .2, style='italic', color=MUTED)
    yb = y - .28
    ax.plot([rows_x, rows_x, span_end - cell * 1.3, span_end - cell * 1.3], [yb - .07, yb, yb, yb - .07],
            color=RUST, lw=1.1, linestyle=DASH)
    ax.text(rows_x + .05, yb + .05, 'from History B', size=10, ha='left', va='bottom', color=RUST)
    y = yb - .2
    if label_above:
        ax.text(rows_x, y, 'History A', size=10.5, weight='bold', color=TEAL, va='top')
        y -= .26
        row_y = y - .26
    else:
        row_y = y - .26
        ax.text(x + .22, row_y + .13, 'History A', size=10.5, weight='bold', color=TEAL, va='center')
    bottom = activity_row(ax, rows_x, row_y, cell, scene, [RUST] * 23 + [TEAL], 'cymbal', RUST, label_above)
    y = lines(ax, x + .22, min(row_y, bottom) - .3, SAME_FOOT, wrap + 2, 10.5, .21, style='italic')
    low = y - .12
    backing(ax, x, top, w, low)
    return low


def lens(ax, cx, cy, h, bulge, edge, face, lw=1.8, ls='-', z=3):
    """A biconvex lens of height h centred at (cx, cy); bulge is half its thickness at the centre."""
    t = [i / 40 - 1 for i in range(81)]
    right = [(cx + bulge * (1 - s * s), cy + s * h / 2) for s in t]
    left = [(cx - bulge * (1 - s * s), cy + s * h / 2) for s in reversed(t)]
    ax.add_patch(Polygon(right + left, closed=True, fc=face, ec=edge, lw=lw, linestyle=ls, zorder=z))


def lens_loop(ax, x, top, w, phone=False, caption_top=None, centre=None):
    """The motivating loop: a lens examines how it bends light and is reshaped by what it finds. Returns the lowest y."""
    ax.text(x + .22, top - .2, LENS_LEFT, size=12.5, weight='bold', va='top')
    cx, cy, h = x + w * .42, centre or top - 1.75, 1.3
    left_end, focus = x + .3, (cx + (1.05 if not phone else 1.25), cy)
    for dy in (-.32, 0, .32):
        ax.plot([left_end, cx], [cy + dy, cy + dy], color=MUTED, lw=1.2, zorder=2)
        ax.plot([cx, focus[0]], [cy + dy, focus[1]], color=MUTED, lw=1.2, zorder=2)
    ax.add_patch(Circle(focus, .045, color=INK, zorder=4))
    lens(ax, cx, cy, h, .22, TEAL, LIGHT[TEAL], lw=2)
    lens(ax, cx, cy, h * .86, .1, TEAL, 'none', lw=1.1, ls=DASH, z=4)
    loop_top = cy + h / 2 + .42
    route = [(focus[0], focus[1] + .08), (focus[0], loop_top), (cx, loop_top), (cx, cy + h / 2 + .03)]
    ax.add_patch(FancyArrowPatch(path=Route(route, [Route.MOVETO] + [Route.LINETO] * 3), arrowstyle='-|>',
                                 mutation_scale=14, color=INK, lw=1.4, linestyle=DASH, joinstyle='miter', zorder=5))
    ax.text((cx + focus[0]) / 2, loop_top + .08, 'looking inward', size=10.5, ha='center', va='bottom', style='italic')
    ax.text(left_end, cy + .5, 'what it looks at', size=9.5, color=MUTED, ha='left', va='bottom')
    ax.text(cx, cy - h / 2 - .1, 'dashed: its earlier shape', size=9.5, color=TEAL, ha='center', va='top', style='italic')
    ax.text(focus[0] + .1, focus[1] - .1, 'what it\nsees', size=9.5, color=MUTED, ha='left', va='top', linespacing=1.2)
    return lines(ax, x + .22, caption_top or cy - h / 2 - .5, 'It examines how it bends what passes through it, and what it finds '
                 'reshapes the lens. The next look, inward or outward, passes through the reshaped lens.',
                 int(w * 12.2), 10.5, .21, style='italic') - .15


def lens_history(ax, x, top, w):
    """The rehearsal fork told as two lenses: the same words, two histories, two meanings. Returns the lowest y."""
    ax.text(x + .22, top - .2, LENS_RIGHT, size=12.5, weight='bold', va='top')
    box_top = top - .62
    y = lines(ax, x + .38, box_top - .16, LENS_QUOTE, int((w - .7) * 11.6), 10.5, .21, style='italic', zorder=2)
    box_low = y - .22
    ax.add_patch(FancyBboxPatch((x + .22, box_low), w - .44, box_top - box_low, boxstyle='round,pad=0,rounding_size=.07',
                                fc=PAPER, ec=RULE, lw=1.2, zorder=1))
    ax.text(x + w - .34, box_low + .08, 'the same words', size=9.5, color=MUTED, ha='right', va='bottom', zorder=2)
    cy, lh = box_low - .78, .8
    ends = [('History A', x + w * .3, .1, TEAL, 'metronome', 'right'), ('History B', x + w * .7, .21, RUST, 'cymbal', 'left')]
    for name, lx, bulge, colour, word, side in ends:
        arrow(ax, (lx, box_low - .03), (lx, cy + lh / 2 + .03), color=MUTED)
        lens(ax, lx, cy, lh, bulge, colour, LIGHT[colour], lw=1.8)
        arrow(ax, (lx, cy - lh / 2 - .03), (lx, cy - lh / 2 - .3), color=MUTED)
        cw = .2 + len(word) * .085
        ax.add_patch(FancyBboxPatch((lx - cw / 2, cy - lh / 2 - .66), cw, .34, boxstyle='round,pad=0,rounding_size=.06',
                                    fc=PAPER, ec=colour, lw=1.5, zorder=3))
        ax.text(lx, cy - lh / 2 - .49, word, size=10, weight='bold', color=colour, ha='center', va='center', zorder=4)
        ax.text(lx, cy - lh / 2 - .74, 'after ' + name, size=9.5, weight='bold', color=colour, ha='center', va='top')
    foot = cy - lh / 2 - 1.12
    return lines(ax, x + .22, foot, LENS_FOOT, int(w * 12.2), 10.5, .21, style='italic') - .15, foot, cy


def lens_figure(ax, h):
    top = heading(ax, .44, h - .3, LENS_TITLE, LENS_SUB, 86) - .3
    right_low, foot, centre = lens_history(ax, 4.11, top, 3.45)
    low = min(lens_loop(ax, .44, top, 3.45, caption_top=foot, centre=centre + .1), right_low)
    for x in (.44, 4.11):
        backing(ax, x, top, 3.45, low)
    return low - .1


def lens_figure_phone(ax, h):
    top = heading(ax, .3, h - .25, 'How self-observation\nchanges the way a model\ninterprets the world', LENS_SUB, 44) - .3
    low = lens_loop(ax, .3, top, 3.9, phone=True)
    backing(ax, .3, top, 3.9, low)
    top = low - .25
    low = lens_history(ax, .3, top, 3.9)[0]
    backing(ax, .3, top, 3.9, low)
    return low - .1


def same_words(ax, h):
    top = heading(ax, .44, h - .3, SAME_TITLE, SAME_SUB, 86) - .3
    return same_words_panels(ax, .44, top, 7.12, 84, True, .15, .62, False, 66) - .1


def same_words_phone(ax, h):
    top = heading(ax, .3, h - .25, 'Same words,\ndifferent past', SAME_SUB, 44) - .3
    return same_words_panels(ax, .3, top, 3.9, 40, False, .128, .42, True, 34) - .1


if __name__ == '__main__':
    if 'lens-loop' in __import__('sys').argv:
        render('lens-loop', 8.0, lens_figure)
        render('lens-loop-phone', 4.5, lens_figure_phone)
        raise SystemExit
    if 'same-words' in __import__('sys').argv:
        render('same-words', 8.0, same_words)
        render('same-words-phone', 4.5, same_words_phone)
        raise SystemExit
    render('inward-loop', 8.0, inward_loop)
    render('inward-loop-phone', 4.5, inward_loop_phone)
    render('inward-loop-door', 8.0, lambda ax, h: inward_loop(ax, h, DOOR_SUB, DOOR_STEPS, DOOR_RETURN))
    render('inward-loop-door-phone', 4.5, lambda ax, h: inward_loop_phone(ax, h, DOOR_SUB, DOOR_STEPS, DOOR_RETURN))
    render('two-ways', 8.0, two_ways)
    render('two-ways-phone', 4.5, two_ways_phone)
    render('correction-story', 8.0, correction_story)
    render('correction-story-phone', 4.5, correction_story_phone)
    render('lens-loop', 8.0, lens_figure)
    render('lens-loop-phone', 4.5, lens_figure_phone)
    render('same-words', 8.0, same_words)
    render('same-words-phone', 4.5, same_words_phone)
