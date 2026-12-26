from datetime import datetime
from zoneinfo import ZoneInfo

h = datetime.now(ZoneInfo("Europe/Copenhagen")).hour
# sky top, sky bottom, sun/moon colour, x, y, room darkness
if 6 <= h < 10:    sky = ("#f7a8b8", "#ffe0a3", "#fff3b0", 18, 30, 0.05)
elif 10 <= h < 17: sky = ("#6ec6ff", "#c9ecff", "#ffe45c", 32, 13, 0)
elif 17 <= h < 21: sky = ("#6a4c93", "#ff8c69", "#ffb347", 44, 30, 0.15)
else:              sky = ("#0b1033", "#27305e", "#f4f1de", 40, 14, 0.35)
top, low, orb, ox, oy, dark = sky

out = []
def r(x, y, w, h_, c, extra=""):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h_}" fill="{c}" {extra}/>')

r(0, 0, 160, 90, "#d9b8e8"); r(0, 72, 160, 18, "#6d4c7d")
# window
r(10, 8, 46, 36, "#5a3550"); r(12, 10, 42, 16, top); r(12, 26, 42, 16, low)
r(ox, oy, 6, 8, orb); r(ox-1, oy+1, 8, 6, orb)
if dark >= 0.35:
    for i, (x, y) in enumerate([(15,13),(22,20),(29,12),(48,23),(19,32),(50,12)]):
        r(x, y, 1, 1, "#fff", f'class="blink" style="animation-delay:{i*0.4}s"')
# skyline
for x, y in [(12,36),(19,33),(25,38),(34,35),(41,39),(47,34)]:
    r(x, y, 7, 42-y, "#4b3869")
    if dark: r(x+2, y+2, 1, 1, "#ffd76a")
r(32, 10, 2, 32, "#5a3550"); r(12, 25, 42, 2, "#5a3550"); r(8, 44, 50, 3, "#7a4a63")
# shelf with books
r(108, 26, 42, 2, "#8a5a44")
for i, c in enumerate(["#c8553d","#2f6690","#e9c46a","#3a7d44","#9b5de5","#c8553d"]):
    r(112+i*4, 16+i%3, 3, 10-i%3, c)

def flower(x, y, c):
    r(x+1, y+2, 1, 6, "#3a7d44"); r(x, y+1, 3, 1, c); r(x+1, y, 1, 3, c); r(x+1, y+1, 1, 1, "#ffe45c")
def vase(x, y, colours):
    for i, c in enumerate(colours):
        flower(x+i*3-2, y-8-(i%2)*2, c)
    r(x, y-2, 7, 7, "#5fa8a0"); r(x+1, y+5, 5, 1, "#3f7f79")

vase(139, 21, ["#ff6f91","#fff","#ffb347"])
# desk
r(20, 58, 120, 4, "#a86b4c"); r(24, 62, 4, 22, "#7a4a35"); r(132, 62, 4, 22, "#7a4a35")
r(108, 62, 24, 14, "#8a5a44"); r(117, 68, 6, 2, "#e9c46a")
# monitor
r(62, 33, 38, 22, "#2b2d42"); r(64, 35, 34, 18, "#1b1b2f")
r(78, 55, 6, 3, "#2b2d42"); r(72, 57, 18, 1, "#2b2d42")
out.append('<text x="81" y="42" font-family="monospace" font-size="4" fill="#39ff14" text-anchor="middle">IDA KIRSTINE</text>')
for i, (w, c) in enumerate([(20,"#ff2e97"),(14,"#6ec6ff"),(24,"#e9c46a")]):
    r(68, 45+i*2.5, w, 1, c)
r(93, 50, 2, 2, "#39ff14", 'class="blink"')
# keyboard, mug with steam
r(68, 59, 24, 2, "#3d405b"); r(100, 52, 7, 6, "#f4f1de"); r(107, 53, 2, 3, "#f4f1de")
for i, x in enumerate([101, 104]):
    r(x, 48, 1, 3, "#fff", f'class="steam" style="animation-delay:{i}s"')
vase(30, 53, ["#ff6f91","#c77dff","#ffb347","#fff"])
# lamp
r(122, 56, 10, 2, "#2b2d42"); r(126, 42, 2, 14, "#2b2d42"); r(120, 38, 12, 5, "#ff8c69")
r(121, 43, 10, 2, "#ffe9a8")
# chair
r(72, 62, 18, 14, "#3d405b"); r(79, 76, 4, 8, "#2b2d42"); r(72, 83, 18, 2, "#2b2d42")
# floor plant
r(146, 72, 10, 10, "#c8553d")
for x, y, w, ht in [(149,54,4,18),(143,60,6,5),(153,58,6,5),(145,67,5,4),(153,66,5,4)]:
    r(x, y, w, ht, "#3a7d44")
# night overlay and lamp glow
if dark:
    r(0, 0, 160, 90, "#141035", f'opacity="{dark}"')
    r(116, 45, 20, 13, "#ffe9a8", 'opacity="0.25"')

css = "<style>.blink{animation:b 2s steps(1) infinite}@keyframes b{50%{opacity:0}}.steam{animation:s 3s steps(4) infinite}@keyframes s{to{transform:translateY(-5px);opacity:0}}</style>"
open("scene.svg", "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 90" width="960" height="540" shape-rendering="crispEdges">' + css + "".join(out) + "</svg>")
