# Spyre army, flat vector. Each piece: front and back views in a 40x40 box
# (game viewBox "1 1 38 38"), ground line at y~31, base to y 35.
S = 'stroke="{line}" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"'
def P(d, fill="{main}", extra=""): return f'<path d="{d}" fill="{fill}" {S}{extra}/>'
def L(d, col="{trim}", w=1.2): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
BASE = P("M12.5 30.8 h15 l2.6 4.2 H9.9 Z", "{shade}") + L("M11.4 33.1 h17.2", "{trim}", 1.1)
EYES = lambda y, x1=18, x2=22, r=0.6: f'<circle cx="{x1}" cy="{y}" r="{r}" fill="{{eye}}"/><circle cx="{x2}" cy="{y}" r="{r}" fill="{{eye}}"/>'
A = {}
# ---- Templar: great helm, plume, kite shield ----
HELM = P("M15.4 14.6 V8.6 C15.4 5.6 17.4 4 20 4 C22.6 4 24.6 5.6 24.6 8.6 V14.6 Z") + L("M15.6 10.9 h8.8")
A["highguard"] = dict(
 front=P("M10 31 L12 15 C13 12 16 11 20 11 C24 11 27 12 28 15 L30 31 Z", "{shade}") + P("M14 31 L15 17 L25 17 L26 31 Z")
  + P("M20 4.2 C22.4 1.2 27 1.4 28.4 4.2 C25.8 3.6 23.6 4.6 22.4 6.2 Z", "{trim}") + HELM
  + '<path d="M16.6 8.2 h6.8 v1.7 h-6.8 Z M19.2 8.2 h1.6 v4.6 h-1.6 Z" fill="{dark}"/>' + EYES(9.05, 17.9, 22.1, 0.55)
  + P("M7.6 16 H19.4 V23.8 C19.4 28.6 13.5 32.2 13.5 32.2 C13.5 32.2 7.6 28.6 7.6 23.8 Z")
  + L("M13.5 18.6 V28 M10.8 22 H16.2", "{trim}", 1.7) + BASE,
 back=P("M29.6 15.6 H33.4 V23.6 C33.4 27.8 31.5 30.4 31.5 30.4 C31.5 30.4 29.6 27.8 29.6 23.6 Z")
  + P("M10.2 31 L12 15 C13 12 16 11 20 11 C24 11 27 12 28 15 L29.8 31 Z") + L("M16.6 15.5 L15.4 29.4 M23.4 15.5 L24.6 29.4", "{shade}", 1.3)
  + L("M11.1 28.4 H28.9", "{trim}", 1.3) + HELM
  + P("M20 4 C23.6 3.6 26.2 7.4 24.6 13.6 C23.8 10 22.2 7.8 20 7.2 Z", "{trim}")
  + '<circle cx="20" cy="12.6" r="1.3" fill="{trim}" stroke="{line}" stroke-width="0.8"/>' + BASE)
# ---- Brute: hulk, tiny head, maul over the shoulder ----
BODY = "M7.6 30.6 C7.4 22.6 9.6 17.6 14.4 16 C17.4 17.6 22.6 17.6 25.6 16 C30.4 17.6 32.6 22.6 32.4 30.6 Z"
A["brute"] = dict(
 front=L("M11.4 20 L6.4 6.6", "{line}", 2.6) + P("M2.6 5 L9.2 2.4 L10.9 6.8 L4.3 9.4 Z", "{shade}")
  + P(BODY) + P("M12.6 17.2 C15.6 21 24.4 21 27.4 17.2 C25 14.8 15 14.8 12.6 17.2 Z", "{shade}")
  + '<circle cx="20" cy="12.4" r="4.7" fill="{main}" ' + S + '/>'
  + '<path d="M16.2 11 h7.6 v2.4 h-7.6 Z" fill="{dark}"/>' + EYES(12.2, 18.2, 21.8, 0.6)
  + L("M14.4 21.2 C17.4 24.6 22.6 24.6 25.6 21.2", "{trim}", 1.3) + '<circle cx="20" cy="24" r="1.4" fill="none" stroke="{trim}" stroke-width="1.2"/>'
  + '<circle cx="9.4" cy="27.4" r="2.9" fill="{main}" ' + S + '/><circle cx="30.6" cy="27.4" r="2.9" fill="{main}" ' + S + '/>' + BASE,
 back=L("M28.6 20 L33.6 6.6", "{line}", 2.6) + P("M37.4 5 L30.8 2.4 L29.1 6.8 L35.7 9.4 Z", "{shade}")
  + P(BODY) + L("M20 18.4 V29.4", "{shade}", 1.3) + L("M13.4 24 C16 22.6 18 22.6 20 24 C22 22.6 24 22.6 26.6 24", "{shade}", 1.2)
  + P("M12.6 17.2 C15.6 20 24.4 20 27.4 17.2 C25 14.8 15 14.8 12.6 17.2 Z", "{shade}")
  + '<circle cx="20" cy="12.4" r="4.7" fill="{main}" ' + S + '/>' + L("M10.6 28.6 H29.4", "{trim}", 1.3) + BASE)
# ---- Wraith: floating tattered shade ----
SHROUD = "M20 3.4 C27.2 3.4 30.6 9 30.6 15.4 L31.6 30.4 L28.4 27.6 L25.6 30.6 L22.8 27.4 L20 30.6 L17.2 27.4 L14.4 30.6 L11.6 27.6 L8.4 30.4 L9.4 15.4 C9.4 9 12.8 3.4 20 3.4 Z"
A["wraith"] = dict(
 front=P(SHROUD) + P("M14.2 16.2 C14.2 11.2 16.8 8.4 20 8.4 C23.2 8.4 25.8 11.2 25.8 16.2 C25.8 19.8 23.2 22 20 22 C16.8 22 14.2 19.8 14.2 16.2 Z", "{dark}")
  + EYES(15.6, 17.5, 22.5, 1.1) + L("M12.6 24.4 C15.6 23 17.8 25.6 20 24.4 C22.2 23.2 24.4 25.6 27.4 24.4", "{trim}", 1.3)
  + P("M9.6 18 L4.6 23.4 L6.2 24.4 L10 20.8 Z") + P("M30.4 18 L35.4 23.4 L33.8 24.4 L30 20.8 Z"),
 back=P(SHROUD) + L("M20 4.2 C18.4 9 18.4 14 20 19", "{shade}", 1.3) + L("M14 13 C14.6 18 14 22 13 26 M26 13 C25.4 18 26 22 27 26", "{shade}", 1.2)
  + L("M12.6 24.4 C15.6 23 17.8 25.6 20 24.4 C22.2 23.2 24.4 25.6 27.4 24.4", "{trim}", 1.3))
# ---- Vanguard: crested helm, spear ----
VHELM = P("M15.6 14.8 V9 C15.6 6 17.6 4.6 20 4.6 C22.4 4.6 24.4 6 24.4 9 V14.8 Z")
CREST = P("M14.6 7.2 C15.2 2.4 24.8 2.4 25.4 7.2 C23 5.4 17 5.4 14.6 7.2 Z", "{trim}")
A["infantry"] = dict(
 front=L("M31.6 32 V5.4", "{line}", 2.2) + P("M31.6 1.8 L33.6 6.2 L31.6 7.6 L29.6 6.2 Z", "{trim}")
  + P("M11.6 31 L13 16.4 L27 16.4 L28.4 31 Z", "{shade}") + P("M14.6 31 L15.6 17 L24.4 17 L25.4 31 Z")
  + L("M15.1 24.2 h9.8") + '<circle cx="29.8" cy="21" r="1.9" fill="{main}" ' + S + '/>'
  + VHELM + CREST + '<path d="M17.4 9 h5.2 v1.8 h-1.7 v4 h-1.8 v-4 h-1.7 Z" fill="{dark}"/>' + EYES(9.9, 18.4, 21.6, 0.5) + BASE,
 back=L("M8.4 32 V5.4", "{line}", 2.2) + P("M8.4 1.8 L10.4 6.2 L8.4 7.6 L6.4 6.2 Z", "{trim}")
  + P("M11.6 31 L13 16 L27 16 L28.4 31 Z") + L("M17 17 L16.2 29.4 M23 17 L23.8 29.4", "{shade}", 1.2) + L("M12.4 28.4 H27.6", "{trim}", 1.2)
  + VHELM + CREST + '<circle cx="10.2" cy="21" r="1.9" fill="{main}" ' + S + '/>' + BASE)
# ---- Archer: hooded, longbow; quiver on the back ----
HOOD = "M20 3.6 C25.6 4.6 27.6 10 27 16.4 L13 16.4 C12.4 10 14.4 4.6 20 3.6 Z"
CLOAK = "M12.4 31 L13.4 15 L26.6 15 L27.6 31 Z"
A["archer"] = dict(
 front=L("M8.6 4.6 Q1.6 17.6 8.6 30.6", "{trim}", 2.2) + L("M8.6 4.6 V30.6", "{line}", 0.8)
  + P(CLOAK) + L("M13 23.8 H27", "{trim}", 1.2) + P(HOOD)
  + P("M16.4 13.6 C16.4 10.4 17.8 8.6 20 8.6 C22.2 8.6 23.6 10.4 23.6 13.6 C23.6 15.4 22 16.4 20 16.4 C18 16.4 16.4 15.4 16.4 13.6 Z", "{dark}")
  + EYES(12.6, 18.6, 21.4, 0.55) + '<circle cx="10.8" cy="21" r="1.8" fill="{main}" ' + S + '/>' + BASE,
 back=L("M31.4 4.6 Q38.4 17.6 31.4 30.6", "{trim}", 2.2) + L("M31.4 4.6 V30.6", "{line}", 0.8)
  + P(CLOAK) + P("M17.2 8.2 L22.6 6.6 L25 21.6 L19.6 23.2 Z", "{shade}")
  + L("M18.4 7.6 L16.6 3.4 M20.4 7 L19.6 2.6 M22.2 6.6 L22.6 2.4", "{line}", 1.3)
  + '<path d="M16 3 L17.2 4.6 M19.2 2 L20 3.8 M22 1.8 L23 3.4" stroke="{trim}" stroke-width="1.4" stroke-linecap="round"/>'
  + P(HOOD) + L("M20 4.4 V15.6", "{shade}", 1.1) + L("M13 27.4 H27", "{trim}", 1.2) + BASE)
# ---- Gargoyle: crouched, wings spread, horns ----
def garg(face):
    w = P("M14.4 18.6 L2.6 8 L4.6 15.6 L1.4 18.8 L6 20.4 L3.6 25 L13.4 24.4 Z") + P("M25.6 18.6 L37.4 8 L35.4 15.6 L38.6 18.8 L34 20.4 L36.4 25 L26.6 24.4 Z")
    rib = L("M13.4 19.6 L5 12.4 M13 21.6 L4.4 19.6 M26.6 19.6 L35 12.4 M27 21.6 L35.6 19.6", "{shade}", 1.1)
    body = '<ellipse cx="20" cy="23.6" rx="7.4" ry="7.6" fill="{main}" ' + S + '/>'
    horns = P("M16 9.6 L13.6 4.4 L17.6 8 Z") + P("M24 9.6 L26.4 4.4 L22.4 8 Z")
    head = '<circle cx="20" cy="12.6" r="4.6" fill="{main}" ' + S + '/>'
    feet = P("M13.6 29.6 L12.4 31.2 H17 Z") + P("M26.4 29.6 L27.6 31.2 H23 Z")
    if face:
        f = '<path d="M16.6 11.6 h6.8 v2.2 h-6.8 Z" fill="{dark}"/>' + EYES(12.7, 18.3, 21.7, 0.6) + L("M17.6 22 L20 25.4 L22.4 22", "{trim}", 1.2)
    else:
        f = L("M20 17.4 V29", "{shade}", 1.3) + L("M16.2 22.4 C18 21.4 22 21.4 23.8 22.4", "{shade}", 1.1)
    return w + rib + body + horns + head + f + feet + BASE
A["gargoyle"] = dict(front=garg(True), back=garg(False))
# ---- Empress: crown, long hair, gown ----
CROWN = P("M15.8 7.4 L15.4 2.8 L17.6 5 L20 1.6 L22.4 5 L24.6 2.8 L24.2 7.4 Z", "{trim}")
A["queen"] = dict(
 front=P("M14.8 19 C14.4 12 15.4 6.8 20 6.8 C24.6 6.8 25.6 12 25.2 19 Z", "{shade}") + P("M20 14.6 L8.6 31 L31.4 31 Z")
  + L("M10.6 28.4 H29.4", "{trim}", 1.3) + L("M17.4 18.4 H22.6", "{trim}", 1.3)
  + '<ellipse cx="20" cy="11.4" rx="3.4" ry="3.9" fill="{main}" ' + S + '/>' + EYES(11.4, 18.7, 21.3, 0.5) + CROWN + BASE,
 back=P("M20 14.6 L8.6 31 L31.4 31 Z") + P("M14.6 9.6 C14.6 6 16.6 4.8 20 4.8 C23.4 4.8 25.4 6 25.4 9.6 L26.6 24 C24 25.6 16 25.6 13.4 24 Z", "{shade}")
  + L("M17.4 9 L16.4 23.4 M20 9 V24.2 M22.6 9 L23.6 23.4", "{line}", 0.8) + L("M10.6 28.4 H29.4", "{trim}", 1.3) + CROWN + BASE)
# ---- Wall: living stone barricade ----
WALL = P("M9.4 31 V12.4 H13.4 V9 H17.6 V12.4 H22.4 V9 H26.6 V12.4 H30.6 V31 Z")
A["wall"] = dict(
 front=WALL + L("M9.6 18 H30.4 M9.6 24.4 H30.4 M15 12.6 V18 M25 12.6 V18 M12.4 18.2 V24.2 M20 24.6 V30.6 M27.6 18.2 V24.2", "{shade}", 1.1)
  + P("M16.6 17 H23.4 V24.2 L20 27.4 L16.6 24.2 Z", "{trim}") + '<path d="M17.4 14 h1.8 v1.1 h-1.8 Z M20.8 14 h1.8 v1.1 h-1.8 Z" fill="{eye}"/>',
 back=WALL + L("M9.6 18 H30.4 M9.6 24.4 H30.4 M15 12.6 V18 M25 12.6 V18 M12.4 18.2 V24.2 M20 18.2 V24.2 M27.6 18.2 V24.2 M16 24.6 V30.6 M24 24.6 V30.6", "{shade}", 1.1))
ORDER = ["queen", "highguard", "brute", "infantry", "archer", "gargoyle", "wraith", "wall"]
NAMES = dict(queen="Empress", highguard="Templar", brute="Brute", infantry="Vanguard", archer="Archer", gargoyle="Gargoyle", wraith="Wraith", wall="Wall")
PAL = {
 "w": dict(main="#f3e9d2", shade="#cdb48a", trim="#e0a62a", line="#3a2a18", dark="#2a1d12", eye="#ffd27a"),
 "b": dict(main="#1d1719", shade="#0b0809", trim="#c8192b", line="#000000", dark="#000000", eye="#ff3b3b"),
}
VARS = dict(main="var(--fill)", shade="var(--shade)", trim="var(--trim)", line="var(--line)", dark="var(--dark)", eye="var(--eye)")
