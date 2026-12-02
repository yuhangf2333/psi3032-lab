"""把讲义 PDF 按页 1:1 还原成网页（每页一张 A4 纸，元素按 PDF 坐标绝对定位）。

    python -I tools/pdf2page.py <讲义.pdf> docs/<实验>.md --assets docs/assets/roteiro/<实验>
        --title "Exp. 7 · Multivibradores" [--lab-data javascripts/<实验>.js]
        [--scene "2.1 Circuito Monoestável=mono-output" ...]

- 文字：逐个 span 定位，字体、字号、粗斜体、颜色与 PDF 相同；每个 span 撑到 PDF 里的宽度。
- 色条、表格线、方框、页脚横线：按 PDF 的矩形还原。
- 插图：嵌入的图片和矢量线稿（连同压在上面的小字、引脚号）从 PDF 按 4 倍分辨率截出，存为 webp。
- 填写处：空表格单元（含合并单元格）、单元格里 “xxx =” 后面或 “xxx = ___ 单位” 中间、
  方框里标签右边、封面 “xxx:” 右边、页面上的大片空白，各放一个透明输入框。
- sources/ 里的 exp5、exp6、exp7 自动载入模型数据与滚动锚点（LAB_PAGES）；其他讲义用 --lab-data 指定模型数据。
"""
import argparse
import html
from pathlib import Path

import pymupdf as fitz
from PIL import Image

# Handout lines that switch the 3D bench to a step (see the "steps" of the
# lab data file). ("text", prefix, step[, variant]) marks the next span, in
# reading order, that starts with the prefix; ("row", page, y, step[, variant])
# marks the leftmost span of a table row whose top is at y (pt).
LAB_PAGES = {
    'exp5': ('javascripts/exp5-wiring.js', [
        ('text', '3. Determinação experimental', 'vt'),
        ('text', 'Tensão de limiar – V', 'vt'),
        ('text', 'Parâmetro de condutividade do transistor', 'kn'),
        ('text', '4. Simulação do amplificador', 'sim-dc'),
        ('text', 'Análise em Corrente Contínua', 'sim-dc'),
        ('text', 'Análise em Corrente alternada e resposta', 'sim-ac'),
        ('text', '5. Montagem e caracterização', 'dc'),
        ('text', 'Caraterização em corrente contínua', 'dc'),
        ('text', 'Caracterização do ponto quiescente', 'ac'),
        ('text', '- Tensão de entrada p/ saturação', 'clip'),
        ('text', 'Caracterização em corrente alternada', 'sweep'),
        ('text', '[2,0 pts] Tabela 1', 'dc'),
        ('text', '[1,5 pts] Tabela 2', 'sweep'),
    ]),
    'exp6': ('javascripts/exp6-wiring.js', [
        ('text', '3.1. (2,0 pontos)', 'static-transfer'),
        ('text', '3.1.1. Utilizando', 'static-transfer'),
        ('text', '3.1.2. Modifique', 'static-current'),
        ('text', '3.2. (2,0 pontos)', 'dynamic'),
        ('text', '3.2.1. Utilizando', 'dynamic', 0),
        ('row', 7, 413.4, 'dynamic', 0), ('row', 7, 438.9, 'dynamic', 1),
        ('text', '3.3. (1,0 pontos)', 'nand'),
        ('text', '3.3.1. Utilizando', 'nand', 0),
        ('row', 8, 516.5, 'nand', 0), ('row', 8, 542.7, 'nand', 1),
        ('row', 8, 569.1, 'nand', 2), ('row', 8, 595.3, 'nand', 3),
        ('text', '3.4. (2,0 pontos)', 'mux'),
        ('text', '3.4.1. Monte', 'mux', 0),
        ('text', '3.4.2 Preencha', 'mux', 0),
        ('row', 9, 544.5, 'mux', 0), ('row', 9, 571.7, 'mux', 1),
        ('row', 9, 598.8, 'mux', 2), ('row', 9, 626.1, 'mux', 3),
        ('text', '3.5. (1,0 ponto)', 'nor'),
    ]),
    'exp7': ('javascripts/exp7-555.js', [
        ('text', '2.1 Circuito Monoestável', 'p21'),
        ('text', '2.2 Circuito Astável', 'p22'),
        ('text', '3. Parte Experimental', 'm31'),
        ('text', '3.1 Circuito Monoestável', 'm31'),
        ('row', 4, 435.2, 'm31'),            # "2.1.1 Meça…" (sic: item 3.1.1)
        ('text', '3.1.2', 'm312'),
        ('text', '3.1.3', 'm313', 0),
        ('text', '3.1.4', 'm314'),
        ('text', '3.1.7', 'm317'),
        ('text', '3.1.8', 'm318'),
        ('text', '3.2 Circuito Astável', 'a32'),
        ('text', '3.2.2', 'a322'),
        ('text', '3.2.3', 'a323'),
        ('text', '3.2.5', 'a325'),
    ]),
}


def norm(text):
    return ' '.join(text.split())


def span_key(pno, span):
    return pno, round(span['bbox'][0], 2), round(span['bbox'][1], 2)


def resolve_markers(doc, specs):
    """→ {span key: (step, variant)} for the marker specifications."""
    spans = []
    for pno, page in enumerate(doc, 1):
        found = [s for b in page.get_text('dict')['blocks'] if b['type'] == 0
                 for l in b['lines'] for s in l['spans'] if s['text'].strip()]
        found.sort(key=lambda s: (round(s['bbox'][1]), s['bbox'][0]))
        spans += [(pno, s) for s in found]
    marks, pos = {}, -1
    for spec in specs:
        if spec[0] == 'row':
            _, page, y, *target = spec
            row = [(p, s) for p, s in spans if p == page and abs(s['bbox'][1] - y) < 3]
            if not row:
                raise ValueError(f'No table row at p{page} y={y}')
            marks[span_key(*min(row, key=lambda t: t[1]['bbox'][0]))] = target
            continue
        _, prefix, *target = spec
        for i in range(pos + 1, len(spans)):
            if norm(spans[i][1]['text']).startswith(prefix):
                marks[span_key(*spans[i])] = target
                pos = i
                break
        else:
            raise ValueError(f'No line starts with {prefix!r} after the previous marker')
    return marks

SYMBOL = {  # Symbol 字体私用区字符 → Unicode
    'a': 'α', 'b': 'β', 'c': 'χ', 'd': 'δ', 'e': 'ε', 'f': 'φ', 'g': 'γ', 'h': 'η', 'i': 'ι', 'k': 'κ',
    'l': 'λ', 'm': 'μ', 'n': 'ν', 'p': 'π', 'q': 'θ', 'r': 'ρ', 's': 'σ', 't': 'τ', 'u': 'υ', 'w': 'ω',
    'x': 'ξ', 'y': 'ψ', 'z': 'ζ', 'D': 'Δ', 'F': 'Φ', 'G': 'Γ', 'L': 'Λ', 'P': 'Π', 'Q': 'Θ', 'S': 'Σ',
    'W': 'Ω', 'X': 'Ξ', 'Y': 'Ψ', '\xb0': '°', '\xb1': '±', '\xb4': '×', '\xb7': '•', '\xa3': '≤',
    '\xb3': '≥', '\xb9': '≠', '\xbb': '≈', '\xae': '→', '\xad': '↑', '\xaf': '↓', '\xac': '←', '\xa5': '∞'}


def symbol_text(text):
    return ''.join(SYMBOL.get(chr(ord(c) - 0xF000), c) if 0xF020 <= ord(c) <= 0xF0FF else c for c in text)


def font_of(span):
    """→ (CSS 字体类, 粗体, 斜体, 用来量空格宽度的 base14 字体)"""
    name = span['font']
    low = name.lower()
    bold = 'bold' in low or bool(span['flags'] & 16)
    italic = 'italic' in low or 'oblique' in low or bool(span['flags'] & 2)
    style = 'bi' if bold and italic else 'bo' if bold else 'it' if italic else 'ro'
    if 'black' in low:
        return 'black', False, italic, 'hebo'
    if 'calibri' in low:
        return 'calibri', bold, italic, {'ro': 'helv', 'bo': 'hebo', 'it': 'heit', 'bi': 'hebi'}[style]
    if 'cambria' in low:
        return 'cambria', bold, italic, 'ti' + style
    if 'arial' in low or 'helvetica' in low or 'verdana' in low or 'tahoma' in low:
        return 'sans', bold, italic, {'ro': 'helv', 'bo': 'hebo', 'it': 'heit', 'bi': 'hebi'}[style]
    if 'courier' in low or 'consolas' in low:
        return 'mono', bold, italic, 'co' + style
    return 'serif', bold, italic, 'ti' + style


def inside(r, box, pad=0.0):
    cx, cy = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2
    return box[0] - pad <= cx <= box[2] + pad and box[1] - pad <= cy <= box[3] + pad


def contains(box, r, pad=0.5):
    return box[0] - pad <= r[0] and box[1] - pad <= r[1] and r[2] <= box[2] + pad and r[3] <= box[3] + pad


def overlaps(a, b, pad=0.0):
    return a[0] - pad < b[2] and b[0] - pad < a[2] and a[1] - pad < b[3] and b[1] - pad < a[3]


def union(a, b):
    return [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])]


def dedupe(values, tol=1.0):
    out = []
    for v in sorted(values):
        if out and v - out[-1] < tol:
            continue
        out.append(v)
    return out


def is_art(dr):
    """矢量线稿（电路、箭头、引脚框…）：曲线、斜线、多段路径、填充多边形、带边框的填充矩形。
    单条横竖线、单个描边矩形、普通填充矩形（色条、表格线）不算。"""
    kinds = {it[0] for it in dr['items']}
    if dr['type'] == 'f':
        return kinds != {'re'}
    if 'c' in kinds or 'qu' in kinds or dr['type'] == 'fs':
        return True
    if kinds == {'re'}:
        return False
    if len(dr['items']) > 1:
        return True
    _, p1, p2 = dr['items'][0][:3]
    return abs(p1.x - p2.x) > 0.5 and abs(p1.y - p2.y) > 0.5


class Page:
    def __init__(self, page, number, args, asset_dir, asset_url):
        self.page, self.n, self.args = page, number, args
        self.W, self.H = page.rect.width, page.rect.height
        self.asset_dir, self.asset_url = asset_dir, asset_url
        self.out = []            # (top, html)
        self.blocks = []         # 占位，用来找空白
        self.fields = 0

    # ---------- 单位 ----------
    def pos(self, x0, y0, x1=None, y1=None):
        s = f'left:{x0 / self.W * 100:.3f}%;top:{y0 / self.H * 100:.3f}%;'
        if x1 is not None:
            s += f'width:{(x1 - x0) / self.W * 100:.3f}%;'
        if y1 is not None:
            s += f'height:{(y1 - y0) / self.H * 100:.3f}%;'
        return s

    def size(self, pt):
        return f'{pt / self.W * 100:.4f}cqw'

    def emit(self, top, markup):
        self.out.append((top, markup))

    # ---------- 解析 ----------
    def collect(self):
        d = self.page.get_text('dict')
        self.spans = [s for b in d['blocks'] if b['type'] == 0 for l in b['lines'] for s in l['spans'] if s['text'].strip()]
        self.images = [list(i['bbox']) for i in self.page.get_image_info()]
        self.drawings = self.page.get_drawings()

    def figures(self):
        """图片和矢量线稿各自为种子，吸收与之接触的线条、小图、小字，合成一张截图。"""
        seeds = [list(b) for b in self.images] + [list(dr['rect']) for dr in self.drawings if is_art(dr)]
        thin = lambda r: (r[2] - r[0]) < 2.2 or (r[3] - r[1]) < 2.2
        pool = [('img', list(b)) for b in self.images]
        pool += [('draw', list(dr['rect']), dr['type']) for dr in self.drawings]
        pool += [('text', list(s['bbox']), s['size']) for s in self.spans]
        clips = []
        for seed in seeds:
            if any(contains(c, seed) for c in clips):
                continue
            box, grown = list(seed), True
            while grown:
                grown = False
                for item in pool:
                    r = item[1]
                    if contains(box, r) or not overlaps(box, r, 1.5):
                        continue
                    if item[0] == 'text' and item[2] >= 10.5:
                        continue       # 正文字号的文字不并进图里，只有图上的小字
                    if item[0] == 'draw' and item[2] == 'f' and thin(r):
                        continue       # 表格线（细的填充矩形）不并进来，免得把整张表吞进图里；描边的连线照常并入
                    box, grown = union(box, r), True
            clips.append(box)
        merged = True                  # 相互重叠的截图合并
        while merged:
            merged = False
            for i in range(len(clips)):
                for j in range(i + 1, len(clips)):
                    if overlaps(clips[i], clips[j], 0.5):
                        clips[i] = union(clips[i], clips.pop(j))
                        merged = True
                        break
                if merged:
                    break
        clips = [c for c in clips if (c[2] - c[0]) > 2 and (c[3] - c[1]) > 2]
        clips.sort(key=lambda c: (c[1], c[0]))
        for i, box in enumerate(clips, 1):
            pix = self.page.get_pixmap(matrix=fitz.Matrix(4, 4), clip=fitz.Rect(*box), alpha=False)
            name = f'p{self.n}-fig{i}.webp'
            Image.frombytes('RGB', (pix.width, pix.height), pix.samples).save(self.asset_dir / name, 'WEBP', quality=90, method=6)
            below = sorted((s for s in self.spans if 0 <= s['bbox'][1] - box[3] < 30), key=lambda s: s['bbox'][1])
            alt = below[0]['text'].strip() if below else ''
            self.emit(box[1], f'<img class="pdf-img" src="{self.asset_url}/{name}" alt="{html.escape(alt)}" style="{self.pos(*box)}" draggable="false">')
            self.blocks.append(box)
        self.clips = clips

    def in_figure(self, r):
        return any(inside(r, c) for c in self.clips)

    def shapes(self):
        self.boxes, self.hlines, self.vlines = [], [], []
        for dr in self.drawings:
            r = list(dr['rect'])
            if self.in_figure(r):
                continue
            w, h = r[2] - r[0], r[3] - r[1]
            if dr['type'] == 'f':
                fill = dr.get('fill') or (0, 0, 0)
                if min(fill) > 0.99:
                    continue
                color = 'rgb(%d %d %d)' % tuple(round(c * 255) for c in fill)
                self.emit(r[1], f'<i class="pdf-fill" style="{self.pos(*r)}background:{color}"></i>')
                if h < 2.2 and w > 3:      # 表格线（双线边框每条约 1.5pt）
                    self.hlines.append(r)
                elif w < 2.2 and h > 3:
                    self.vlines.append(r)
                else:
                    self.blocks.append(r)
            else:
                lw = dr.get('width') or 1
                bw = f'max(1px,{self.size(lw)})'
                if h < 0.5:   # 水平线
                    self.emit(r[1], f'<i class="pdf-rule" style="{self.pos(r[0], r[1] - lw / 2, r[2])}border-top-width:{bw}"></i>')
                    if w > 3:
                        self.hlines.append([r[0], r[1] - lw / 2, r[2], r[1] + lw / 2])
                elif w < 0.5:
                    self.emit(r[1], f'<i class="pdf-vrule" style="{self.pos(r[0] - lw / 2, r[1], None, r[3])}border-left-width:{bw}"></i>')
                    if h > 3:
                        self.vlines.append([r[0] - lw / 2, r[1], r[0] + lw / 2, r[3]])
                else:
                    self.emit(r[1], f'<i class="pdf-box" style="{self.pos(*r)}border-width:{bw}"></i>')
                    self.boxes.append(r)
                    self.blocks.append(r)

    def texts(self):
        self.lines = []
        scenes = self.args.scene_map
        for s in self.spans:
            r = list(s['bbox'])
            if self.in_figure(r):
                continue
            family, bold, italic, base = font_of(s)
            text = s['text']
            if 'Symbol' in s['font']:
                text = symbol_text(text)
            # 行首空格在浏览器里会被吞掉：改成向右的偏移
            lead = len(text) - len(text.lstrip())
            if lead:
                r[0] += fitz.get_text_length(' ' * lead, fontname=base, fontsize=s['size'])
                text = text.lstrip()
            core = text.rstrip()
            trail = len(text) - len(core)
            space = fitz.get_text_length(' ' * trail, fontname=base, fontsize=s['size'])
            avail = (r[2] - r[0]) - space
            style = self.pos(r[0], r[1]) + f'font-size:{self.size(s["size"])};'
            cls = ['pdf-t']
            if family != 'serif':
                cls.append(family)
            if bold:
                cls.append('b')
            if italic:
                cls.append('i')
            # 每个 span 都给出 PDF 里的宽度：多词的两端对齐撑开；浏览器排得更宽时由 lab-doc.js 横向收紧
            style += f'width:{avail / self.W * 100:.3f}%;'
            if ' ' in core.strip():
                cls.append('j')
            if s['color'] != 0:
                style += f'color:#{s["color"]:06x};'
            attrs = ''
            target = self.args.marks.get(span_key(self.n, s))
            if target:
                attrs = f' data-step="{target[0]}"' + (f' data-variant="{target[1]}"' if len(target) > 1 else '')
            for prefix, scene in scenes:
                if core.strip().startswith(prefix):
                    attrs = f' data-scene="{scene}"'
            self.emit(r[1], f'<span class="{" ".join(cls)}"{attrs} style="{style}">{html.escape(core)}</span>')
            self.lines.append((r, s, core))
            self.blocks.append(r)

    # ---------- 填写处 ----------
    def field(self, rect, size, kind='input'):
        self.fields += 1
        key = f'p{self.n}-{self.fields}'
        st = self.pos(*rect) + f'font-size:{self.size(size)};'
        if kind == 'input':
            self.emit(rect[1], f'<input class="pdf-field" data-key="{key}" style="{st}" aria-label="Campo {key}">')
        else:
            self.emit(rect[1], f'<textarea class="pdf-area" data-key="{key}" style="{st}" aria-label="Espaço para resposta {key}"></textarea>')

    def table_cells(self):
        """先把相互接触的表格线分成一张张表，再逐表找单元格（含合并单元格）。"""
        lines = [('h', r) for r in self.hlines] + [('v', r) for r in self.vlines]
        parent = list(range(len(lines)))

        def find(i):
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i
        for i in range(len(lines)):
            for j in range(i + 1, len(lines)):
                if overlaps(lines[i][1], lines[j][1], 1.5):
                    parent[find(i)] = find(j)
        tables = {}
        for i, (kind, r) in enumerate(lines):
            tables.setdefault(find(i), ([], []))[0 if kind == 'h' else 1].append(r)
        for H, V in tables.values():
            if H and V:
                self.table_grid(H, V)

    def table_grid(self, H, V):
        ys = dedupe([(r[1] + r[3]) / 2 for r in H])
        xs = dedupe([(r[0] + r[2]) / 2 for r in V])

        def cover(segs, a, b):
            return sum(max(0.0, min(s1, b) - max(s0, a)) for s0, s1 in segs)

        def has_h(y, x0, x1):
            segs = [(r[0], r[2]) for r in H if abs((r[1] + r[3]) / 2 - y) < 1.0]
            return cover(segs, x0, x1) >= (x1 - x0) * 0.9

        def has_v(x, y0, y1):
            segs = [(r[1], r[3]) for r in V if abs((r[0] + r[2]) / 2 - x) < 1.0]
            return cover(segs, y0, y1) >= (y1 - y0) * 0.8

        seen = set()
        for yi in range(len(ys) - 1):
            for xi in range(len(xs) - 1):
                if xs[xi + 1] - xs[xi] < 4 or ys[yi + 1] - ys[yi] < 4:
                    continue           # 双线边框之间的窄缝
                if not (has_h(ys[yi], xs[xi], xs[xi + 1]) and has_v(xs[xi], ys[yi], ys[yi + 1])):
                    continue           # 不是某个单元格的左上角
                k = xi + 1             # 向右找右边框（跨列合并）
                while k < len(xs) - 1 and not has_v(xs[k], ys[yi], ys[yi + 1]):
                    k += 1
                j = yi + 1             # 向下找下边框（跨行合并）
                while j < len(ys) - 1 and not has_h(ys[j], xs[xi], xs[k]):
                    j += 1
                if not (has_v(xs[k], ys[yi], ys[yi + 1]) and has_h(ys[j], xs[xi], xs[k])):
                    continue
                cell = (xs[xi], ys[yi], xs[k], ys[j])
                if cell in seen:
                    continue
                seen.add(cell)
                self.cell_fields(cell)

    def cell_fields(self, cell):
        x0, y0, x1, y1 = cell
        spans = [(r, s, core) for r, s, core in self.lines if inside(r, [x0 + 1, y0 + 0.5, x1 - 1, y1 - 0.5])]
        if not spans:
            tall = y1 - y0 > 30
            self.field([x0 + 2.5, y0 + 1.2, x1 - 2, y1 - 0.8], 11, 'area' if tall else 'input')
            self.blocks.append(list(cell))
            return
        rows = []                      # 按行分组：“I_D =    mA”
        for item in sorted(spans, key=lambda t: (t[0][1] + t[0][3]) / 2):
            yc = (item[0][1] + item[0][3]) / 2
            if rows and abs(yc - rows[-1][0]) < 4.5:
                rows[-1][1].append(item)
            else:
                rows.append([yc, [item]])
        for _, row in rows:
            row.sort(key=lambda t: t[0][0])
            size = max(s['size'] for _, s, _ in row)
            top, bottom = min(r[1] for r, _, _ in row) - 1, max(r[3] for r, _, _ in row) + 1
            for (ra, _, _), (rb, _, _) in zip(row, row[1:]):
                if rb[0] - ra[2] >= 16:
                    self.field([ra[2] + 2, top, rb[0] - 2, bottom], size)
            r_last, _, core = row[-1]
            room = x1 - r_last[2]
            # “V_t =” 后面留空 → 填写；“Waveform Function:” 这类标签格的值在隔壁格，只在后面空得多时才放
            if (core.endswith('=') and room >= 20) or (core.endswith(':') and room >= 60):
                self.field([r_last[2] + 2, top, x1 - 3, bottom], size)

    def box_fields(self):
        for b in self.boxes:
            labels = [(r, s) for r, s, _ in self.lines if inside(r, b)]
            if not labels:
                continue
            x = max(r[2] for r, _ in labels) + 1
            size = max(s['size'] for _, s in labels)
            self.field([x, b[1] + 3, b[2] - 3, b[3] - 3], size)

    def label_fields(self):
        if self.n != 1:
            return
        for r, s, core in self.lines:
            if not core.endswith(':'):
                continue
            right = [o for o, _, _ in self.lines if o is not r and abs((o[1] + o[3]) / 2 - (r[1] + r[3]) / 2) < 4 and o[0] > r[2]]
            if right:
                continue
            x1 = min(self.args.right, r[2] + 260)
            self.field([r[2] + 6, r[1] - 1, x1, r[3] + 1], max(11, s['size'] - 2))

    def blank_areas(self):
        if self.n == 1:
            return
        bottom_limit = min([r[1] for r, _, core in self.lines if r[1] > self.H * 0.9] + [self.H - 60]) - 10
        items = sorted((b for b in self.blocks if b[3] < bottom_limit), key=lambda b: b[1])
        y = 60.0
        gaps = []
        for b in items:
            if b[1] - y > self.args.gap:
                gaps.append((y, b[1]))
            y = max(y, b[3])
        if bottom_limit - y > self.args.gap:
            gaps.append((y, bottom_limit))
        for y0, y1 in gaps:
            self.field([self.args.left, y0 + 8, self.args.right, y1 - 8], 11, kind='area')

    def render(self):
        self.collect()
        self.figures()
        self.shapes()
        self.texts()
        self.table_cells()
        self.box_fields()
        self.label_fields()
        self.blank_areas()
        body = '\n'.join(m for _, m in sorted(self.out, key=lambda t: t[0]))
        return f'<section class="pdf-page" data-page="{self.n}" aria-label="Página {self.n}">\n{body}\n</section>'


def text_margins(doc):
    """正文的左右边界（第 2 页起，去掉零星离群值），用来放大片空白的答题框。"""
    x0s, x1s = [], []
    for page in list(doc)[1:]:
        for b in page.get_text('dict')['blocks']:
            if b['type'] == 0:
                for l in b['lines']:
                    for s in l['spans']:
                        if s['text'].strip() and s['size'] >= 9:
                            x0s.append(s['bbox'][0])
                            x1s.append(s['bbox'][2])
    if not x0s:
        return 72.0, doc[0].rect.width - 72
    x0s.sort()
    x1s.sort()
    return x0s[len(x0s) // 50], x1s[-1 - len(x1s) // 50]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('pdf')
    ap.add_argument('out_md')
    ap.add_argument('--assets', required=True, help='插图输出目录（docs 下）')
    ap.add_argument('--title', required=True)
    ap.add_argument('--lab-data', help='右侧三维模型数据文件，实验 5、6 讲义有预设')
    ap.add_argument('--scene', action='append', default=[], help='"行首文字=scene"')
    ap.add_argument('--gap', type=float, default=64, help='多大的空白（pt）放答题框')
    ap.add_argument('--left', type=float, help='答题框左边界（pt），默认按正文自动取')
    ap.add_argument('--right', type=float, help='答题框右边界（pt），默认按正文自动取')
    args = ap.parse_args()
    args.scene_map = [tuple(s.split('=', 1)) for s in args.scene]
    stem = Path(args.pdf).stem.lower()
    preset = LAB_PAGES.get(stem)
    stepped = bool(preset) and args.lab_data in (None, preset[0])
    if stepped:
        args.lab_data = preset[0]

    out_md = Path(args.out_md)
    asset_dir = Path(args.assets)
    asset_dir.mkdir(parents=True, exist_ok=True)
    for old in asset_dir.glob('p*-fig*.webp'):
        old.unlink()
    docs = next(p for p in [out_md.parent, *out_md.parents] if p.name == 'docs')
    asset_url = asset_dir.resolve().relative_to(docs.resolve()).as_posix()

    doc = fitz.open(args.pdf)
    args.marks = resolve_markers(doc, preset[1]) if stepped else {}
    left, right = text_margins(doc)
    args.left = args.left if args.left is not None else left
    args.right = args.right if args.right is not None else right
    pages = [Page(p, i, args, asset_dir, asset_url).render() for i, p in enumerate(doc, 1)]
    w, h = doc[0].rect.width, doc[0].rect.height
    meta = f'---\ntitle: {args.title}\ntemplate: lab.html\n'
    if args.lab_data:
        meta += f'lab_data: {args.lab_data}\n'
    meta += ('hide:\n  - navigation\n  - toc\n---\n\n'
             f'<!-- 由 tools/pdf2page.py 从 {Path(args.pdf).name} 生成，改内容请改 PDF 后重新生成 -->\n\n')
    body = f'<div class="pdf-doc" style="--pdf-ratio:{w:.1f}/{h:.1f}">\n' + '\n'.join(pages) + '\n</div>\n'
    out_md.write_text(meta + body, encoding='utf-8')
    print(f'{out_md}: {len(pages)} pages, margins {args.left:.1f}–{args.right:.1f} pt')


if __name__ == '__main__':
    main()
