# Generates the project card illustrations in content/assets/projects/ (run from that folder: python3 ../../../scripts/project-illustrations.py).
import math, random
W,H=800,500
def head(c1,c2,acc):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{acc}" stop-opacity="0.35"/><stop offset="1" stop-color="{acc}" stop-opacity="0"/></radialGradient>
<pattern id="dots" width="20" height="20" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#ffffff" opacity="0.06"/></pattern></defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#dots)"/>'''

# 1. Use Case Library: catalogue grid + lens
random.seed(7); acc="#9b85ff"
s=head("#1d1846","#0c0d22",acc)
cols,rows,sz,gap=14,8,34,10
x0=(W-(cols*sz+(cols-1)*gap))/2; y0=(H-(rows*sz+(rows-1)*gap))/2
lx,ly,lr=520,235,105
s+=f'<circle cx="{lx}" cy="{ly}" r="190" fill="url(#glow)"/>'
for r in range(rows):
    for c in range(cols):
        x=x0+c*(sz+gap); y=y0+r*(sz+gap); cx,cy=x+sz/2,y+sz/2
        inside=math.hypot(cx-lx,cy-ly)<lr
        v=random.random()
        if inside:
            op=0.35+0.65*v if v>0.25 else 0.15
            s+=f'<rect x="{x:.1f}" y="{y:.1f}" width="{sz}" height="{sz}" rx="7" fill="{acc}" opacity="{op:.2f}"/>'
            if v>0.6: s+=f'<path d="M{x+9:.1f} {cy:.1f}h{sz-18}M{x+9:.1f} {cy+7:.1f}h{(sz-18)*0.6:.1f}" stroke="#0c0d22" stroke-width="2.5" stroke-linecap="round" opacity="0.55"/>'
        else:
            op=0.10+0.14*v
            s+=f'<rect x="{x:.1f}" y="{y:.1f}" width="{sz}" height="{sz}" rx="7" fill="none" stroke="#ffffff" stroke-opacity="{op:.2f}" stroke-width="1.5"/>'
s+=f'<circle cx="{lx}" cy="{ly}" r="{lr}" fill="none" stroke="#ffffff" stroke-opacity="0.85" stroke-width="5"/>'
s+=f'<circle cx="{lx}" cy="{ly}" r="{lr+10}" fill="none" stroke="{acc}" stroke-opacity="0.35" stroke-width="2"/>'
a=math.radians(45); sx,sy=lx+(lr+4)*math.cos(a),ly+(lr+4)*math.sin(a)
s+=f'<path d="M{sx:.1f} {sy:.1f}L{sx+80:.1f} {sy+80:.1f}" stroke="#ffffff" stroke-opacity="0.85" stroke-width="16" stroke-linecap="round"/></svg>'
open('use-case-library.svg','w').write(s)

# 2. Vault door + tower
acc="#ff9a4c"
s=head("#2b160b","#0d0a0a",acc)
# tower silhouette with windows
tx,tw=70,230
s+=f'<rect x="{tx}" y="40" width="{tw}" height="{H}" fill="#ffffff" opacity="0.03"/>'
random.seed(3)
for r in range(24):
    for c in range(9):
        lit=random.random()<0.12
        s+=f'<rect x="{tx+14+c*24}" y="{58+r*19}" width="14" height="9" fill="{acc if lit else "#ffffff"}" opacity="{0.55 if lit else 0.06}"/>'
cx,cy=530,250
s+=f'<circle cx="{cx}" cy="{cy}" r="230" fill="url(#glow)"/>'
s+=f'<circle cx="{cx}" cy="{cy}" r="185" fill="#170e0a" stroke="#ffffff" stroke-opacity="0.18" stroke-width="2"/>'
s+=f'<circle cx="{cx}" cy="{cy}" r="165" fill="none" stroke="{acc}" stroke-opacity="0.8" stroke-width="3"/>'
for i in range(16):
    a=2*math.pi*i/16; bx,by=cx+175*math.cos(a),cy+175*math.sin(a)
    s+=f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="5" fill="{acc}" opacity="0.75"/>'
for i in range(72):
    a=2*math.pi*i/72; r1=120 if i%6 else 110; 
    s+=f'<line x1="{cx+r1*math.cos(a):.1f}" y1="{cy+r1*math.sin(a):.1f}" x2="{cx+130*math.cos(a):.1f}" y2="{cy+130*math.sin(a):.1f}" stroke="#ffffff" stroke-opacity="{0.55 if i%6==0 else 0.22}" stroke-width="{2.5 if i%6==0 else 1.2}"/>'
s+=f'<circle cx="{cx}" cy="{cy}" r="100" fill="none" stroke="#ffffff" stroke-opacity="0.15" stroke-width="1.5"/>'
for k in range(3):
    a=math.radians(-90+k*120+15)
    s+=f'<line x1="{cx}" y1="{cy}" x2="{cx+78*math.cos(a):.1f}" y2="{cy+78*math.sin(a):.1f}" stroke="{acc}" stroke-width="10" stroke-linecap="round"/>'
    s+=f'<circle cx="{cx+78*math.cos(a):.1f}" cy="{cy+78*math.sin(a):.1f}" r="12" fill="{acc}"/>'
s+=f'<circle cx="{cx}" cy="{cy}" r="26" fill="#170e0a" stroke="{acc}" stroke-width="6"/>'
# seven seals
for i in range(7):
    x=cx-90+i*30; lit=i<6
    s+=f'<circle cx="{x}" cy="{cy+215}" r="7" fill="{acc if lit else "none"}" stroke="{acc}" stroke-width="2" opacity="{0.9 if lit else 0.6}"/>'
s+='</svg>'
open('escape-room.svg','w').write(s)

# 3. Skills: agent hub + modules
acc="#3fd4c2"
s=head("#082624","#0a1218",acc)
cx,cy=400,250
s+=f'<circle cx="{cx}" cy="{cy}" r="210" fill="url(#glow)"/>'
mods=[(150,110),(150,250),(150,390),(650,110),(650,250),(650,390)]
for (x,y) in mods:
    mx=(cx+x)/2
    s+=f'<path d="M{cx} {cy}C{mx} {cy} {mx} {y} {x+(70 if x<cx else -70)} {y}" fill="none" stroke="{acc}" stroke-opacity="0.45" stroke-width="2" stroke-dasharray="2 7" stroke-linecap="round"/>'
random.seed(5)
for (x,y) in mods:
    bx=x-70; by=y-40
    s+=f'<rect x="{bx}" y="{by}" width="140" height="80" rx="12" fill="#0d1c22" stroke="#ffffff" stroke-opacity="0.18" stroke-width="1.5"/>'
    s+=f'<rect x="{bx+14}" y="{by+14}" width="44" height="8" rx="4" fill="{acc}" opacity="0.85"/>'
    for j in range(3):
        w=60+random.random()*50
        s+=f'<rect x="{bx+14}" y="{by+32+j*12}" width="{w:.0f}" height="5" rx="2.5" fill="#ffffff" opacity="0.18"/>'
# hub hexagon
pts=" ".join(f"{cx+62*math.cos(math.radians(60*i-30)):.1f},{cy+62*math.sin(math.radians(60*i-30)):.1f}" for i in range(6))
s+=f'<polygon points="{pts}" fill="#0d1c22" stroke="{acc}" stroke-width="3"/>'
s+=f'<path transform="translate({cx-24},{cy-24}) scale(2)" d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9z" fill="{acc}"/>'
s+='</svg>'
open('skills.svg','w').write(s)
