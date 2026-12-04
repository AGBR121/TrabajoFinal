"""Convierte los diagramas de secuencia Mermaid (.mmd) de esta carpeta a .drawio editable.

Usa el mismo estilo que devuelve el servidor MCP de draw.io al convertir Mermaid
(líneas de vida, marcos alt/opt/loop, mensajes y respuestas punteadas). Así el
.drawio sale del mismo texto que el .png y los nombres no se pueden separar.
Uso: python mmd_a_drawio.py  (convierte todos los *_DSS.mmd y *_DSD_*.mmd)
Solo entiende el subconjunto de Mermaid que usan estos diagramas.
"""
import glob
import html
import re

LIFE = ("shape=umlLifeline;perimeter=lifelinePerimeter;whiteSpace=wrap;html=1;container=1;"
        "dropTarget=0;collapsible=0;recursiveResize=0;outlineConnect=0;portConstraint=eastwest;"
        "rounded=1;arcSize=10;size=44;fillColor=#EEF4FF;strokeColor=#9DB8F2;fontColor=#1B1F24;"
        "fontSize=14;fontStyle=1;")
ACTOR = ("shape=umlLifeline;perimeter=lifelinePerimeter;participant=umlActor;html=1;container=1;"
         "dropTarget=0;collapsible=0;recursiveResize=0;outlineConnect=0;portConstraint=eastwest;"
         "verticalAlign=top;spacingTop=36;labelBackgroundColor=default;fontSize=14;fontStyle=1;")
MSG = ("html=1;verticalAlign=bottom;spacingBottom=2;edgeStyle=sequenceEdgeStyle;curved=0;rounded=0;"
       "endArrow=block;endFill=1;endSize=8;strokeColor=#5A626E;fontColor=#1B1F24;fontSize=13;"
       "labelBackgroundColor=none;")
FRAME = ("shape=umlFrame;whiteSpace=wrap;html=1;pointerEvents=0;recursiveResize=0;container=1;"
         "collapsible=0;fontStyle=1;fontSize=13;width=50;height=22;fillColor=none;strokeColor=#B8C0CC;"
         "fontColor=#1B1F24;")
TEXT = "text;html=1;align=left;verticalAlign=middle;fontSize=13;fontColor=#1B1F24;"
NOTA = "shape=note;whiteSpace=wrap;html=1;size=10;fillColor=#FFF9DB;strokeColor=#E9D58A;fontSize=12;"
LINE = "line;strokeWidth=1;dashed=1;fillColor=none;html=1;strokeColor=#B8C0CC;"

ARROW = re.compile(r"^\s*(\w+)\s*(-->>|->>|-\)|--\))\s*(\w+)\s*:\s*(.*)$")
NOTE = re.compile(r"^\s*Note over ([\w, ]+):\s*(.*)$")
PART = re.compile(r"^\s*(create\s+)?(actor|participant)\s+(\w+)\s+as\s+(.*)$")


def esc(t):
    return html.escape(t, quote=True)


def convertir(texto):
    parts, order, cells, frames, stack, notas = {}, [], [], [], [], []
    y, n = 109, 0
    for raw in texto.splitlines():
        line = raw.strip()
        m = PART.match(line)
        if m:
            pid = m.group(3)
            parts[pid] = {"label": m.group(4), "actor": m.group(2) == "actor",
                          "create": bool(m.group(1)), "y0": 20}
            order.append(pid)
            if m.group(1):
                parts[pid]["y0"] = y - 22
            continue
        if re.match(r"^(alt|opt|loop)\b", line):
            kind, cond = line.split(" ", 1)
            stack.append({"kind": kind, "conds": [(y, cond)], "y0": y - 14, "depth": len(stack)})
            y += 30
            continue
        if line.startswith("else"):
            stack[-1]["conds"].append((y, line[4:].strip()))
            y += 30
            continue
        if line == "end":
            f = stack.pop()
            f["y1"] = y
            frames.append(f)
            y += 18
            continue
        m = NOTE.match(line)
        if m:
            notas.append({"sobre": [x.strip() for x in m.group(1).split(",")], "y": y, "texto": m.group(2)})
            y += 40
            continue
        m = ARROW.match(line)
        if m:
            a, kind, b, label = m.groups()
            n += 1
            cells.append({"id": f"msg{n}", "src": a, "dst": b, "y": y,
                          "dashed": kind.startswith("--"), "label": label})
            y += 58 if a == b else 39
    # posiciones horizontales
    # cada mensaje necesita, entre sus dos líneas de vida, espacio para su texto
    for pid in order:
        parts[pid]["w"] = max(110, int(len(parts[pid]["label"]) * 8.2) + 24)
    centro = {}
    for k, pid in enumerate(order):
        w = parts[pid]["w"]
        c = 50 + w / 2 if k == 0 else centro[order[k - 1]] + (parts[order[k - 1]]["w"] + w) / 2 + 40
        for m in cells:
            a, b = sorted((order.index(m["src"]), order.index(m["dst"])))
            if b == k and a != b:
                c = max(c, centro[order[a]] + len(m["label"]) * 7 + 30)
        centro[pid] = c
        parts[pid]["x"] = round(c - w / 2)
    right = max(parts[p]["x"] + parts[p]["w"] for p in order)
    bottom = y + 20
    out = ['<mxfile host="mmd_a_drawio.py"><diagram name="Página-1"><mxGraphModel adaptiveColors="auto"><root>',
           '<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
    for pid in order:
        p = parts[pid]
        style = ACTOR if p["actor"] else LIFE
        out.append(f'<mxCell id="{pid}" value="{esc(p["label"])}" style="{style}" vertex="1" parent="1">'
                   f'<mxGeometry x="{p["x"]}" y="{p["y0"]}" width="{p["w"]}" height="{bottom - p["y0"]}" as="geometry"/></mxCell>')
    for i, f in enumerate(frames):
        fx = 42 + f["depth"] * 8
        fw = right - fx + 8 - f["depth"] * 8
        fid = f"frame{i}"
        out.append(f'<mxCell id="{fid}" value="{f["kind"]}" style="{FRAME}" vertex="1" parent="1">'
                   f'<mxGeometry x="{fx}" y="{f["y0"]}" width="{fw}" height="{f["y1"] - f["y0"]}" as="geometry"/></mxCell>')
        for j, (cy, cond) in enumerate(f["conds"]):
            ry = cy - f["y0"] - 12
            if j:
                out.append(f'<mxCell id="{fid}_l{j}" style="{LINE}" vertex="1" parent="{fid}">'
                           f'<mxGeometry y="{ry - 6}" width="{fw}" height="8" as="geometry"/></mxCell>')
            out.append(f'<mxCell id="{fid}_c{j}" value="[{esc(cond)}]" style="{TEXT}" vertex="1" parent="{fid}">'
                       f'<mxGeometry x="{58 if j == 0 else 8}" y="{ry if j else 0}" width="{len(cond) * 7 + 20}" height="22" as="geometry"/></mxCell>')
    for c in cells:
        s, d = parts[c["src"]], parts[c["dst"]]
        style = MSG + ("dashed=1;" if c["dashed"] else "")
        if c["src"] == c["dst"]:
            cx = s["x"] + s["w"] / 2 + 40
            pts = f'<mxPoint x="{cx}" y="{c["y"]}"/><mxPoint x="{cx}" y="{c["y"] + 22}"/>'
        else:
            mid = ((s["x"] + s["w"] / 2) + (d["x"] + d["w"] / 2)) / 2
            pts = f'<mxPoint x="{mid}" y="{c["y"]}"/>'
        out.append(f'<mxCell id="{c["id"]}" value="{esc(c["label"])}" style="{style}" edge="1" parent="1" '
                   f'source="{c["src"]}" target="{c["dst"]}"><mxGeometry relative="1" as="geometry">'
                   f'<Array as="points">{pts}</Array></mxGeometry></mxCell>')
    for i, nt in enumerate(notas):
        xs = [parts[p]["x"] for p in nt["sobre"]] + [parts[p]["x"] + parts[p]["w"] for p in nt["sobre"]]
        out.append(f'<mxCell id="nota{i}" value="{esc(nt["texto"])}" style="{NOTA}" vertex="1" parent="1">'
                   f'<mxGeometry x="{min(xs)}" y="{nt["y"] - 14}" width="{max(max(xs) - min(xs), 200)}" height="30" as="geometry"/></mxCell>')
    out.append("</root></mxGraphModel></diagram></mxfile>")
    return "\n".join(out)


if __name__ == "__main__":
    for ruta in sorted(glob.glob("*_DSS.mmd") + glob.glob("*_DSD_*.mmd")):
        destino = ruta[:-4] + ".drawio"
        with open(ruta, encoding="utf-8") as f, open(destino, "w", encoding="utf-8") as g:
            g.write(convertir(f.read()))
        print("generado", destino)
