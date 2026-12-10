domains = [("Transactivation", 1, 61, "#4C9BE8"), ("Proline-rich", 62, 93, "#F2A93B"),
           ("DNA-binding", 94, 292, "#5CB85C"), ("Linker", 293, 324, "#BBBBBB"),
           ("Tetramerization", 325, 356, "#9B6BD1"), ("C-terminal", 357, 393, "#E8794C")]
mutations = [("R175H", 175), ("R248Q", 248), ("R273H", 273)]
scale = 2.4
x0 = 40

svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1020" height="260" font-family="Arial">',
       '<rect width="1020" height="260" fill="white"/>',
       '<text x="40" y="30" font-size="18" font-weight="bold">p53 protein (393 amino acids): domains and hotspot mutations</text>']

for name, s, e, c in domains:
    x = x0 + (s - 1) * scale
    w = (e - s + 1) * scale
    svg.append('<rect x="%s" y="110" width="%s" height="40" fill="%s" stroke="black"/>' % (x, w, c))

for name, pos in mutations:
    x = x0 + (pos - 0.5) * scale
    svg.append('<line x1="%s" y1="75" x2="%s" y2="110" stroke="red" stroke-width="3"/>' % (x, x))
    svg.append('<circle cx="%s" cy="72" r="5" fill="red"/>' % x)
    svg.append('<text x="%s" y="60" font-size="14" fill="red" text-anchor="middle">%s</text>' % (x, name))

lx = 40
for name, s, e, c in domains:
    svg.append('<rect x="%s" y="205" width="14" height="14" fill="%s" stroke="black"/>' % (lx, c))
    svg.append('<text x="%s" y="217" font-size="12">%s (%s-%s)</text>' % (lx + 20, name, s, e))
    lx += 165

svg.append('</svg>')
open("p53_plot.svg", "w").write("\n".join(svg))
print("Saved p53_plot.svg")