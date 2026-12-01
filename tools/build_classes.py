#!/usr/bin/env python3
"""Writes the "Choose your class" cards into index.html (between the CLASSES markers).

Run from the repo root:  python3 tools/build_classes.py

Facts come from the game repo (RPG-Minecraft, branch deployed to the server, Dec 1 2026):
  - stats and starting gear: config/puffish_skills/categories/class_select/definitions.json
  - starting spells, first tree ability and subclasses: datapacks/generators/abilities.py
If a class changes in game, update CLASSES here and rerun.
"""
import html
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 12x12 pixel icons. '.' is empty; other letters map to PAL colours.
PAL = {
    'w': '#eef3f6', 'L': '#a9bcc8', 'S': '#6c7f8c', 'b': '#8a5a2b', 'd': '#5a3a1c', 'g': '#ffcf3f',
    'p': '#c08bff', 'P': '#7d3fd6', 'r': '#ff4b3e', 'G': '#6bd14a', 'D': '#2f7a24', 's': '#f0c08f',
    'c': '#6ff0ee', 'y': '#fff3a0', 'k': '#2a2a33', 'o': '#ff9b3f',
}
ICONS = {
    'sword': [
        '..........ww', '.........wLw', '........wLw.', '.......wLw..', '......wLw...', '.....wLw....',
        '.g..wLw.....', '..gwLw......', '...gw.......', '..bdg.......', '.bd..g......', 'bd..........'],
    'bow': [
        '......bbb...', '.....b...w..', '....b....w..', '...b.....w..', '..b......w..', '.b.......w..',
        '.b.......w..', '..b......w..', '...b.....w..', '....b....w..', '.....b...w..', '......bbb...'],
    'staff': [
        '........pp..', '.......pPPp.', '.......pPPp.', '........pp..', '.......b....', '......b.....',
        '.....b......', '....b.......', '...b........', '..b.........', '.b..........', 'b...........'],
    'dagger': [
        '............', '.........ww.', '........wLw.', '.......wLw..', '......wLw...', '.....wLw....',
        '..g.wLw.....', '...gLw......', '....g.......', '...kg.......', '..kk........', '.kk.........'],
    'cross': [
        '....yggy....', '....ygGy....', '....yggy....', 'yyyyyggyyyyy', 'yggggggggggy', 'yggggggggggy',
        'yyyyyggyyyyy', '....yggy....', '....yggy....', '....yggy....', '....yggy....', '....yyyy....'],
    'shield': [
        '.LLLLLLLLLL.', 'LwwwwggwwwwL', 'LwwwwggwwwwL', 'LwwwwggwwwwL', 'LggggggggggL', 'LggggggggggL',
        'LwwwwggwwwwL', 'LwwwwggwwwwL', '.LwwwggwwwL.', '..LwwggwwL..', '...LwggwL...', '....LLLL....'],
    'leaf': [
        '........GGG.', '......GGGGG.', '.....GGDGGG.', '....GGDGGGG.', '...GGDGGGG..', '..GGDGGGG...',
        '..GDGGGG....', '.GDGGGG.....', '.DGGGG......', 'D.GG........', 'D...........', '............'],
    'fist': [
        '............', '...ss.ss....', '..sssssss...', '..sksksks...', '..sssssss.s.', '..sssssssss.',
        '..sssssssss.', '..ssssssss..', '...ssssss...', '...cccccc...', '...cccccc...', '............'],
}


def svg(icon):
    rects = []
    for y, row in enumerate(ICONS[icon]):
        for x, ch in enumerate(row):
            if ch != '.':
                rects.append(f'<rect x="{x}" y="{y}" width="1" height="1" fill="{PAL[ch]}"/>')
    return ('<svg width="36" height="36" viewBox="0 0 12 12" shape-rendering="crispEdges" aria-hidden="true">' + ''.join(rects) + '</svg>')


# hearts = 10 + bonus/2 ; style tags drive the filter
CLASSES = [
    dict(key='fighter', name='Fighter', color='#ff5a4a', icon='sword', role='Front-line melee', tags=['Melee', 'Tank'],
         hearts=12, stats=[('+2 armor', 'up'), ('+1 attack damage', 'up')],
         gear='Iron sword, shield, leather chestplate, 8 bread',
         start=None, first=('Charge', 'dash forward and knock aside whatever is in the way'),
         subs=[('Champion', 'Echoing Strikes, Blood Slash'), ('Warlord', 'Stomp, Shockwave')],
         pick='You want to be in the thick of it and take hits for the group.'),
    dict(key='ranger', name='Ranger', color='#6bd14a', icon='bow', role='Bow and scouting', tags=['Ranged'],
         hearts=11, stats=[('+10% speed', 'up'), ('+10% ranged damage', 'up')],
         gear='Ranger Longbow (Infinity), leather cap, 8 bread',
         start=None, first=('Arrow Volley', 'a rain of arrows on the spot you aim at'),
         subs=[('Marksman', 'Fire Arrow, Magic Arrow'), ('Warden', 'Poison Arrow, Root')],
         pick='You like fighting from a distance and never running out of arrows.'),
    dict(key='mage', name='Mage', color='#c08bff', icon='staff', role='Spells, glass cannon', tags=['Magic'],
         hearts=9, stats=[('+50 mana', 'mana'), ('cooldowns halved', 'up'), ('+25% mana regen', 'mana')],
         gear='Class spell book, leather chestplate, 2 healing potions',
         start='Firebolt, Icicle, Magic Missile, Ball Lightning, Shield',
         first=('Counterspell', 'cancel the magic around you'),
         subs=[('Pyromancer', 'Fireball, Blaze Storm'), ('Arcanist', 'Ray of Frost, Teleport')],
         pick='You want the most spells from day one, and can keep your distance.'),
    dict(key='rogue', name='Rogue', color='#b9bfd6', icon='dagger', role='Fast, strikes first', tags=['Melee', 'Stealth'],
         hearts=10, stats=[('+15% speed', 'up'), ('+10% attack speed', 'up'), ('+1 luck', 'up')],
         gear='Dagger (iron sword), leather boots, 8 bread',
         start=None, first=('Evasion', 'for a while, you slip away from incoming hits'),
         subs=[('Assassin', 'Shadow Slash, Heartstop'), ('Shadowdancer', 'Invisibility, Blood Step')],
         pick='You like speed, surprise and getting out before the fight turns.'),
    dict(key='cleric', name='Cleric', color='#fff07a', icon='cross', role='Healer and support', tags=['Magic', 'Support'],
         hearts=11, stats=[('+25 mana', 'mana'), ('cooldowns halved', 'up'), ('+25% mana regen', 'mana')],
         gear="Cleric's Club, shield, 4 healing potions, class spell book",
         start='Wisp, Guiding Bolt, Divine Smite, Heal, Healing Circle',
         first=('Cleanse', 'wash bad effects like poison off yourself'),
         subs=[('Hospitaller', 'Greater Heal, stronger Healing Circle'), ('Inquisitor', 'stronger Wisp, Sunbeam')],
         pick='You play with friends and want to keep everyone standing.'),
    dict(key='paladin', name='Paladin', color='#ffb43f', icon='shield', role='Holy tank', tags=['Melee', 'Tank', 'Support'],
         hearts=12, stats=[('+4 armor', 'up'), ('-5% speed', 'down'), ('cooldowns -25%', 'up')],
         gear='Iron sword, shield, chainmail chestplate, class spell book',
         start='Divine Smite, Guiding Bolt, Heal',
         first=('Fortify', 'extra protective hearts for you and allies near you'),
         subs=[('Guardian', 'Shield, Blessing of Life'), ('Crusader', 'stronger Divine Smite, Flaming Strike')],
         pick='You want heavy armor and a little holy magic to back it up.'),
    dict(key='druid', name='Druid', color='#2ee07a', icon='leaf', role='Nature magic', tags=['Magic', 'Support'],
         hearts=11, stats=[('+25 mana', 'mana'), ('+1 luck', 'up'), ('cooldowns halved', 'up')],
         gear='Leather chestplate, 32 sweet berries, 2 regeneration potions, class spell book',
         start='Poison Arrow, Acid Orb, Poison Breath, Stomp, Root',
         first=('Oakskin', 'skin like bark: you take less damage for a while'),
         subs=[('Circle of the Grove', 'Cloud of Regeneration, Firefly Swarm'), ('Circle of the Wild', 'Summon Polar Bear, Earthquake')],
         pick='You like poisons, roots and, later, a polar bear on your side.'),
    dict(key='monk', name='Monk', color='#6ff0ee', icon='fist', role='Unarmed and mobile', tags=['Melee'],
         hearts=11, stats=[('+1 armor', 'up'), ('+2 attack damage', 'up'), ('+10% speed', 'up')],
         gear='No weapon: leather leggings, 8 bread',
         start=None, first=('Haste', 'move and strike faster for a while'),
         subs=[('Open Hand', 'Gust, Stomp'), ('Way of the Wind', 'Thunder Step, Frost Step')],
         pick='You want to fight with your fists and move faster than anyone.'),
]


def hearts(n):
    base = min(n, 10)
    out = ''.join('<i></i>' for _ in range(base))
    out += ''.join('<i class="bonus"></i>' for _ in range(max(0, n - 10)))
    out += ''.join('<i class="lost"></i>' for _ in range(max(0, 10 - n)))
    return f'<div class="hearts" aria-label="{n} hearts">{out}<small>{n} hearts</small></div>'


def card(c):
    e = html.escape
    stats = ''.join(f'<li class="{k}">{e(t)}</li>' for t, k in c['stats'])
    tags = ''.join(f'<span>{e(t)}</span>' for t in c['tags'])
    start = (f'<dt>Spells from day one</dt><dd><em>{e(c["start"])}</em></dd>' if c['start']
             else '<dt>Spells from day one</dt><dd>None. Abilities come from your skill tree (K).</dd>')
    subs = ' or '.join(f'<b>{e(s)}</b> ({e(sp)})' for s, sp in c['subs'])
    return f'''      <article class="cls panel" id="cls-{c['key']}" style="--c:{c['color']}" data-name="{e(c['name'])}" data-tags="{' '.join(c['tags'])}">
        <div class="top"><div class="icon">{svg(c['icon'])}</div><div><h3>{e(c['name'])}</h3><div class="role">{e(c['role'])}</div></div></div>
        <div class="style">{tags}</div>
        {hearts(c['hearts'])}
        <ul class="stats">{stats}</ul>
        <p class="small" style="margin:0">{e(c['pick'])}</p>
        <button type="button" class="more-btn" aria-expanded="false" aria-controls="class-detail">What you get</button>
        <div class="cls-more">
          <dl>
            <div><dt>Starting gear</dt><dd>{e(c['gear'])}</dd></div>
            <div>{start}</div>
            <div><dt>First tree ability</dt><dd><em>{e(c['first'][0])}</em>: {e(c['first'][1])}</dd></div>
            <div><dt>Subclass later</dt><dd>{subs}</dd></div>
          </dl>
        </div>
      </article>'''


def main():
    path = os.path.join(ROOT, 'index.html')
    s = open(path, encoding='utf-8').read()
    block = '\n'.join(card(c) for c in CLASSES)
    s2 = re.sub(r'(<!-- CLASSES:START -->).*?(<!-- CLASSES:END -->)', lambda m: m.group(1) + '\n' + block + '\n      ' + m.group(2), s, flags=re.S)
    assert s2 != s or '<!-- CLASSES:START -->' in s
    open(path, 'w', encoding='utf-8').write(s2)
    print('wrote', len(CLASSES), 'class cards')


if __name__ == '__main__':
    main()
