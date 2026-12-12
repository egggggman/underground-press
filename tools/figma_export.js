() => {
// UP-015A DOM -> live-text SVG exporter. Reads the browser's resolved layout of a production page master.
// Output units: pt (page 792x1224). No tracing, no OCR: geometry and text come from the page's own layout engine.
const PT = 0.75; const MODE = window.__UPMODE || '';
const page = document.querySelector('.page');
const R = (n) => +(n * PT).toFixed(2);
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const notes = [], assets = [], layout = [], defs = [], grains = [];
let uid = 0, svgCount = 0;

// ---- neutralise transforms so boxes are measured in layout space; re-apply as SVG transforms
const tfm = new Map();
document.querySelectorAll('.page *').forEach(e => {
  if (e.closest('svg') && e.tagName.toLowerCase() !== 'svg') return;
  const cs = getComputedStyle(e);
  if (cs.transform !== 'none') tfm.set(e, { m: cs.transform, o: cs.transformOrigin });
});
tfm.forEach((v, e) => e.style.setProperty('transform', 'none', 'important'));
const pr = page.getBoundingClientRect();

function col(c) { // css colour -> [hex, alpha]
  const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return [c, 1];
  const p = m[1].split(',').map(s => parseFloat(s)); const a = p.length > 3 ? p[3] : 1;
  const h = '#' + [0, 1, 2].map(i => Math.round(p[i]).toString(16).padStart(2, '0')).join('');
  return [h, a];
}
const fillAttr = (c) => { const [h, a] = col(c); return `fill="${h}"` + (a < 1 ? ` fill-opacity="${+a.toFixed(3)}"` : ''); };
const cv = document.createElement('canvas').getContext('2d');
const asc = {};
function ascent(cs) {
  const k = cs.font + '|' + cs.letterSpacing; if (asc[k]) return asc[k];
  cv.font = cs.font; cv.letterSpacing = cs.letterSpacing === 'normal' ? '0px' : cs.letterSpacing;
  const m = cv.measureText('Hxg'); return asc[k] = { a: m.fontBoundingBoxAscent, d: m.fontBoundingBoxDescent };
}
function tx(t, cs) { const x = cs.textTransform; return x === 'uppercase' ? t.toUpperCase() : x === 'lowercase' ? t.toLowerCase() : x === 'capitalize' ? t.replace(/\b\w/g, c => c.toUpperCase()) : t; }
function nm(e) { const c = (e.getAttribute && e.getAttribute('class')) || ''; return (e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (c ? '.' + c.trim().split(/\s+/).join('.') : '')); }
function box(e) { const r = e.getBoundingClientRect(); return { x: (r.x - pr.x) * PT, y: (r.y - pr.y) * PT, w: r.width * PT, h: r.height * PT }; }

function shadowRects(e, b, cs, rx) {
  let out = '';
  if (cs.boxShadow === 'none') return out;
  // computed form: "rgba(r,g,b,a) Xpx Ypx Bpx Spx[, ...]"
  const parts = cs.boxShadow.split(/,(?![^(]*\))/);
  for (const p of parts) {
    if (/inset/.test(p)) { notes.push(`inset box-shadow not exported: ${nm(e)}`); continue; }
    const cm = p.match(/rgba?\([^)]+\)/); const nums = p.replace(cm ? cm[0] : '', '').match(/-?[\d.]+px/g) || [];
    if (!cm || nums.length < 2) continue;
    const [dx, dy, bl = 0, sp = 0] = nums.map(parseFloat);
    let flt = '';
    if (bl > 0) { const id = 'f' + (++uid); defs.push(`<filter id="${id}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="${R(bl / 2)}"/></filter>`); flt = ` filter="url(#${id})"`; }
    out += `<rect x="${R(dx) + b.x - R(sp)}" y="${R(dy) + b.y - R(sp)}" width="${b.w + 2 * R(sp)}" height="${b.h + 2 * R(sp)}" rx="${rx}" ${fillAttr(cm[0])}${flt} data-effect="box-shadow"/>`;
  }
  return out;
}

function stOf(cs) { return { ff: cs.fontFamily, fs: cs.fontSize, fw: cs.fontWeight, fst: cs.fontStyle, color: cs.color, ls: cs.letterSpacing, ts: cs.textShadow, tt: cs.textTransform, lh: cs.lineHeight, ta: cs.textAlign }; }
function fontStr(st) { return `${st.fst} ${st.fw} ${st.fs} ${st.ff}`; }
function ascentS(st) { const k = fontStr(st) + '|' + st.ls; if (asc[k]) return asc[k]; cv.font = fontStr(st); cv.letterSpacing = st.ls === 'normal' ? '0px' : st.ls; const m = cv.measureText('Hxg'); return asc[k] = { a: m.fontBoundingBoxAscent, d: m.fontBoundingBoxDescent }; }
function emitText(s, x, topPx, l0, r0, st, parentName, hyph) {
  const fa = ascentS(st); const X = (l0 - pr.x) * PT; const y = (topPx - pr.y + fa.a) * PT;
  cv.font = fontStr(st); cv.letterSpacing = st.ls === 'normal' ? '0px' : st.ls; const nat = cv.measureText(s).width; const meas = r0 - l0;
  const tl = (!hyph && Math.abs(nat - meas) > 1.2) ? ` textLength="${R(meas)}" lengthAdjust="spacing"` : '';
  const ls = st.ls !== 'normal' ? ` letter-spacing="${R(parseFloat(st.ls))}"` : '';
  const attrs = `font-family="${esc(st.ff.replace(/"/g, "'"))}" font-size="${R(parseFloat(st.fs))}" font-weight="${st.fw}" font-style="${st.fst}"${ls} xml:space="preserve"`;
  let out = '';
  if (st.ts !== 'none' && !hyph) {
    const m = st.ts.match(/(rgba?\([^)]+\))\s+(-?[\d.]+)px\s+(-?[\d.]+)px\s+([\d.]+)px/);
    if (m) { out += `<text x="${+(X + R(parseFloat(m[2]))).toFixed(2)}" y="${+(y + R(parseFloat(m[3]))).toFixed(2)}" ${attrs} ${fillAttr(m[1])}${tl} data-effect="text-shadow">${esc(s)}</text>`; if (+m[4] > 0) notes.push(`text-shadow blur flattened to hard shadow: ${parentName}`); }
  }
  out += `<text x="${+X.toFixed(2)}" y="${+y.toFixed(2)}" ${attrs} ${fillAttr(st.color)}${tl}${hyph ? ' data-effect="hyphenation-glyph"' : ''}>${esc(s)}</text>`;
  if (!hyph) layout.push({ kind: 'textline', parent: parentName, x: +X.toFixed(2), y: +((topPx - pr.y) * PT).toFixed(2), w: R(meas), h: R(fa.a + fa.d), baseline_y: +y.toFixed(2), text: s, family: st.ff.split(',')[0].replace(/["']/g, ''), size_pt: R(parseFloat(st.fs)), weight: st.fw, style: st.fst, color: st.color, line_height_pt: st.lh === 'normal' ? 'normal' : R(parseFloat(st.lh)), letter_spacing: st.ls, align: st.ta, transform: st.tt });
  return out;
}
function textOf(tn, cs, b0) {
  const raw = tn.textContent; if (!/\S/.test(raw)) return '';
  const el = tn.parentElement; const base = stOf(cs); let out = '';
  // drop caps / ::first-letter styling
  let skipIdx = -1, flSt = null;
  const firstText = (() => { const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let n; while (n = w.nextNode()) if (/\S/.test(n.textContent)) return n; return null; })();
  if (firstText === tn) {
    const fl = getComputedStyle(el, '::first-letter');
    if (fl.float !== 'none' || fl.fontSize !== cs.fontSize || fl.color !== cs.color || fl.fontFamily !== cs.fontFamily) {
      skipIdx = raw.search(/\S/); flSt = Object.assign({}, base, { ff: fl.fontFamily, fs: fl.fontSize, fw: fl.fontWeight, fst: fl.fontStyle, color: fl.color, ls: fl.letterSpacing, ts: fl.textShadow, tt: fl.textTransform });
    }
  }
  const rg = document.createRange(); const chars = [];
  for (let i = 0; i < raw.length; i++) {
    rg.setStart(tn, i); rg.setEnd(tn, i + 1); const r = rg.getBoundingClientRect();
    if (r.width === 0 && r.height === 0) continue; chars.push({ i, c: raw[i], l: r.left, t: r.top, r: r.right, b: r.bottom });
  }
  const minH = Math.min(...chars.map(c => c.b - c.t)); const fA = ascentS(base);
  chars.forEach(ch => { if (ch.b - ch.t > 1.6 * minH) { // glyph that straddles a hyphenated break: take the second-line part
    cv.font = fontStr(base); const wch = cv.measureText(ch.c).width; ch.t = ch.b - minH; ch.r = ch.l + wch; } });
  const lines = []; let cur = null, prev = null;
  for (const ch of chars) {
    if (ch.i === skipIdx) { out += emitText(tx(ch.c, flSt), 0, ch.t, ch.l, ch.r, flSt, nm(el), false); prev = null; continue; }
    const cy = (ch.t + ch.b) / 2;
    if (!cur || Math.abs(cy - cur.cy) > 3 || (prev && ch.l < prev.r - 8)) { cur = { t: ch.t, cy, cl: [], cr: [], s: '', idx: [] }; lines.push(cur); }
    cur.s += ch.c; cur.cl.push(ch.l); cur.cr.push(ch.r); cur.idx.push(ch.i); prev = ch;
  }
  lines.forEach((ln, li) => {
    const full = tx(ln.s, base); const lead = full.match(/^\s*/)[0].length; const trail = full.match(/\s*$/)[0].length;
    const s = full.trim(); if (!s) return;
    const l0 = ln.cl[lead], r0 = ln.cr[full.length - trail - 1];
    out += emitText(s, 0, ln.t, l0, r0, base, nm(el), false);
    // hyphenation glyph: the line ends mid-word and the browser hyphenated it (no whitespace in the source between the two lines)
    const nx = lines[li + 1];
    if (nx && cs.hyphens !== 'manual' && cs.hyphens !== 'none') {
      const lastIdx = ln.idx[full.length - trail - 1]; const nlead = tx(nx.s, base).match(/^\s*/)[0].length; const nextIdx = nx.idx[nlead];
      if (nextIdx !== undefined && /[A-Za-z]$/.test(s) && /[A-Za-z]/.test(raw[nextIdx]) && !/\s/.test(raw.slice(lastIdx + 1, nextIdx))) out += emitText('-', 0, ln.t, r0, r0 + parseFloat(base.fs) * 0.3, base, nm(el), true);
    }
  });
  return out;
}

const IDS = new Set();
function sid(e) { let b = nm(e).replace(/[^A-Za-z0-9_.#-]/g, '_').slice(0, 60); let id = 'L' + (++uid) + '_' + b; IDS.add(id); return id; }

function inlineSvg(e, b, id) {
  const n = ++svgCount; const c = e.cloneNode(true);
  // freeze page-CSS-driven presentation on classed descendants
  const src = [e, ...e.querySelectorAll('*')], dst = [c, ...c.querySelectorAll('*')];
  src.forEach((s, i) => { const d = dst[i]; if (s.getAttribute && s.getAttribute('class')) { const cs = getComputedStyle(s); ['fill', 'stroke', 'stroke-width', 'opacity', 'font-family', 'font-size', 'font-weight'].forEach(p => { if (!d.getAttribute(p)) d.style.setProperty(p, cs.getPropertyValue(p)); }); } });
  const KEEP = new Set(['defs', 'style', 'clippath', 'lineargradient', 'radialgradient', 'pattern', 'mask', 'filter', 'marker', 'symbol', 'title', 'desc']);
  const vis = src.map(x => x.nodeType === 1 && getComputedStyle(x).visibility !== 'hidden');
  const keep = src.map((x, i) => vis[i] || KEEP.has(x.tagName.toLowerCase()) || (MODE === 'ink' && src.some((y, j) => j !== i && x.contains(y) && vis[j])));
  if (MODE === 'ink') { const anyVis = vis.some((v, i) => v && i > 0 && !KEEP.has(src[i].tagName.toLowerCase())); if (!anyVis) return ''; }
  for (let i = src.length - 1; i > 0; i--) { const stay = MODE === 'ink' ? keep[i] : vis[i] || KEEP.has(src[i].tagName.toLowerCase()); if (!stay && dst[i].parentNode) dst[i].remove(); }
  let h = [...c.childNodes].map(nd => new XMLSerializer().serializeToString(nd)).join('').split(' xmlns="http://www.w3.org/2000/svg"').join('').split(' xmlns:xlink="http://www.w3.org/1999/xlink"').join(''); const ids = [...h.matchAll(/\sid="([^"]+)"/g)].map(m => m[1]);
  ids.forEach(i => { h = h.split(`id="${i}"`).join(`id="s${n}_${i}"`).split(`url(#${i})`).join(`url(#s${n}_${i})`).split(`href="#${i}"`).join(`href="#s${n}_${i}"`); });
  const vb = e.getAttribute('viewBox') || `0 0 ${e.getAttribute('width') || b.w} ${e.getAttribute('height') || b.h}`;
  const par = e.getAttribute('preserveAspectRatio') || 'xMidYMid meet';
  return `<svg id="${id}" x="${+b.x.toFixed(2)}" y="${+b.y.toFixed(2)}" width="${+b.w.toFixed(2)}" height="${+b.h.toFixed(2)}" viewBox="${vb}" preserveAspectRatio="${par}" overflow="visible" data-source="inline-svg">${h}</svg>`;
}

function bgLayers(e, b, cs, id) {
  const bi = cs.backgroundImage; if (bi === 'none') return '';
  let out = '';
  if (/^url\(/.test(bi)) {
    const um = bi.match(/url\("(data:image\/svg\+xml[^"]*)"\)/);
    const bs = (cs.backgroundSize || 'auto').split(' ').map(parseFloat); const tw = bs[0] || 400 * 1, th = bs[1] || bs[0] || 400;
    if (um) {
      grains.push({ id, uri: decodeURIComponent(um[1].replace(/^data:image\/svg\+xml;utf8,/, '')), opacity: cs.opacity, blend: cs.mixBlendMode, tile_px: 400 });
      out += `<g id="${id}_PAPER_GRAIN_OPTIONAL" display="none" data-effect="paper-grain" data-note="tile in paper_grain_tile.svg; CSS: 400px tile, multiply, opacity ${cs.opacity}"/>`;
    } else notes.push(`url() background not exported: ${nm(e)}`);
  } else if (/^radial-gradient/.test(bi)) {
    const g = bi.match(/radial-gradient\(\s*(?:at\s+([\d.]+)%\s+([\d.]+)%,\s*)?(rgba?\([^)]+\))\s+([\d.]+)%,\s*(rgba?\([^)]+\))\s+([\d.]+)%\)/);
    if (g) {
      const px = (g[1] || 50) / 100, py = (g[2] || 50) / 100; const cx = b.x + b.w * px, cy = b.y + b.h * py;
      const dx = Math.max(px, 1 - px) * b.w, dy = Math.max(py, 1 - py) * b.h; const rx = dx * Math.SQRT2, ry = dy * Math.SQRT2;
      const gid = 'g' + (++uid); const [h1, a1] = col(g[3]), [h2, a2] = col(g[5]);
      defs.push(`<radialGradient id="${gid}" gradientUnits="userSpaceOnUse" cx="${cx.toFixed(2)}" cy="${cy.toFixed(2)}" r="${rx.toFixed(2)}" gradientTransform="translate(${cx.toFixed(2)} ${cy.toFixed(2)}) scale(1 ${(ry / rx).toFixed(4)}) translate(${(-cx).toFixed(2)} ${(-cy).toFixed(2)})"><stop offset="${g[4] / 100}" stop-color="${h1}" stop-opacity="${a1}"/><stop offset="${g[6] / 100}" stop-color="${h2}" stop-opacity="${a2}"/></radialGradient>`);
      out += `<rect id="${id}_bg" x="${b.x}" y="${b.y}" width="${b.w}" height="${b.h}" fill="url(#${gid})" data-effect="vignette"/>`;
    } else notes.push(`gradient not exported: ${nm(e)}: ${bi.slice(0, 80)}`);
  } else notes.push(`background-image not exported: ${nm(e)}`);
  return out;
}

function boxPaint(e, b, cs, id) {
  let out = '';
  const rad = parseFloat(cs.borderTopLeftRadius) || 0; const rx = R(rad);
  out += shadowRects(e, b, cs, rx);
  const [bgh, bga] = col(cs.backgroundColor);
  if (bga > 0) out += `<rect id="${id}_fill" x="${+b.x.toFixed(2)}" y="${+b.y.toFixed(2)}" width="${+b.w.toFixed(2)}" height="${+b.h.toFixed(2)}" rx="${rx}" ${fillAttr(cs.backgroundColor)}/>`;
  const sides = ['Top', 'Right', 'Bottom', 'Left'].map(s => ({ w: parseFloat(cs['border' + s + 'Width']) || 0, st: cs['border' + s + 'Style'], c: cs['border' + s + 'Color'] }));
  const any = sides.some(s => s.w > 0 && s.st !== 'none');
  if (any) {
    const same = sides.every(s => s.w === sides[0].w && s.st === sides[0].st && s.c === sides[0].c);
    const dash = (s) => s.st === 'dashed' ? ` stroke-dasharray="${R(s.w * 3)} ${R(s.w * 2)}"` : s.st === 'dotted' ? ` stroke-dasharray="${R(s.w)} ${R(s.w)}"` : '';
    const st = (s) => { const [h, a] = col(s.c); return `stroke="${h}"${a < 1 ? ` stroke-opacity="${a}"` : ''} stroke-width="${R(s.w)}"${dash(s)}`; };
    if (same && sides[0].w > 0) { const h = R(sides[0].w) / 2; out += `<rect id="${id}_border" x="${+(b.x + h).toFixed(2)}" y="${+(b.y + h).toFixed(2)}" width="${+(b.w - 2 * h).toFixed(2)}" height="${+(b.h - 2 * h).toFixed(2)}" rx="${rx}" fill="none" ${st(sides[0])}/>`; }
    else {
      const [t, r, bt, l] = sides;
      if (t.w > 0 && t.st !== 'none') out += `<line x1="${b.x}" y1="${+(b.y + R(t.w) / 2).toFixed(2)}" x2="${+(b.x + b.w).toFixed(2)}" y2="${+(b.y + R(t.w) / 2).toFixed(2)}" ${st(t)}/>`;
      if (bt.w > 0 && bt.st !== 'none') out += `<line x1="${b.x}" y1="${+(b.y + b.h - R(bt.w) / 2).toFixed(2)}" x2="${+(b.x + b.w).toFixed(2)}" y2="${+(b.y + b.h - R(bt.w) / 2).toFixed(2)}" ${st(bt)}/>`;
      if (l.w > 0 && l.st !== 'none') out += `<line x1="${+(b.x + R(l.w) / 2).toFixed(2)}" y1="${b.y}" x2="${+(b.x + R(l.w) / 2).toFixed(2)}" y2="${+(b.y + b.h).toFixed(2)}" ${st(l)}/>`;
      if (r.w > 0 && r.st !== 'none') out += `<line x1="${+(b.x + b.w - R(r.w) / 2).toFixed(2)}" y1="${b.y}" x2="${+(b.x + b.w - R(r.w) / 2).toFixed(2)}" y2="${+(b.y + b.h).toFixed(2)}" ${st(r)}/>`;
    }
  }
  return out;
}

let order = 0;
function walk(e, depth) {
  const tag = e.tagName.toLowerCase(); const cs = getComputedStyle(e);
  if (cs.display === 'none') return '';
  const hidden = cs.visibility === 'hidden' || (MODE === 'ink' && e === page); if (hidden && MODE !== 'ink') return ''; const paint = !hidden;
  const b0 = e.getBoundingClientRect(); const b = box(e);
  if (tag !== 'svg' && b0.width < 0.01 && b0.height < 0.01 && !e.childNodes.length) return '';
  const id = sid(e); const rec = { kind: 'element', id, z_order: ++order, depth, tag, class: (e.getAttribute('class') || ''), x: +b.x.toFixed(2), y: +b.y.toFixed(2), w: +b.w.toFixed(2), h: +b.h.toFixed(2), position: cs.position, display: cs.display, z_index: cs.zIndex };
  if (e.hasAttribute('data-pz')) { rec.protected = true; rec.data_pz = e.getAttribute('data-pz'); }
  if (e.classList.contains('pz')) rec.protected = true;
  if (cs.columnCount !== 'auto') { const n = parseInt(cs.columnCount), g = parseFloat(cs.columnGap) * PT; rec.columns = { count: n, gap_pt: +g.toFixed(2), column_width_pt: +((b.w - g * (n - 1)) / n).toFixed(2) }; }
  if (cs.display.includes('grid')) rec.grid = { template_columns_pt: cs.gridTemplateColumns.split(' ').map(v => R(parseFloat(v))), template_rows_pt: cs.gridTemplateRows.split(' ').map(v => R(parseFloat(v))), gap_pt: R(parseFloat(cs.columnGap) || 0) };
  if (cs.display.includes('flex')) rec.flex = { direction: cs.flexDirection, gap_pt: R(parseFloat(cs.columnGap) || 0) };
  if (paint) layout.push(rec);
  let g = '';
  // paint order: shadow/background/border, then children in DOM order (z-index sorted for positioned siblings)
  if (tag === 'svg') {
    if (paint) g += inlineSvg(e, b, id);
  } else if (tag === 'img') {
    if (paint) {
    const src = e.currentSrc || e.src; const nameOnly = decodeURIComponent(src.split('/').pop().split('?')[0]);
    const fit = cs.objectFit; const par = fit === 'cover' ? 'xMidYMid slice' : fit === 'fill' || fit === 'none' && false ? 'none' : 'xMidYMid meet';
    if (/\.svg$/i.test(nameOnly)) g += `<g id="${id}" data-inline-svg-src="${esc(src)}" data-x="${b.x.toFixed(2)}" data-y="${b.y.toFixed(2)}" data-w="${b.w.toFixed(2)}" data-h="${b.h.toFixed(2)}" data-par="${par}"/>`;
    else { assets.push({ src, name: nameOnly }); g += `<image id="${id}" href="assets/${esc(nameOnly)}" x="${b.x.toFixed(2)}" y="${b.y.toFixed(2)}" width="${b.w.toFixed(2)}" height="${b.h.toFixed(2)}" preserveAspectRatio="${par}"/>`; }
    rec.src = nameOnly; }
  } else {
    if (!paint) { /* ink-mode ancestor: structure only */ } else if (cs.display === 'inline') {
      const rects = [...e.getClientRects()]; const bgc = col(cs.backgroundColor);
      if (bgc[1] > 0) rects.forEach(r => { g += `<rect x="${((r.x - pr.x) * PT).toFixed(2)}" y="${((r.y - pr.y) * PT).toFixed(2)}" width="${(r.width * PT).toFixed(2)}" height="${(r.height * PT).toFixed(2)}" ${fillAttr(cs.backgroundColor)}/>`; });
    } else {
      g += boxPaint(e, b, cs, id) + bgLayers(e, b, cs, id);
    }
    const kids = [...e.childNodes].map((n, i) => ({ n, i, z: n.nodeType === 1 ? (parseInt(getComputedStyle(n).zIndex) || 0) : 0 })).sort((a, c) => a.z - c.z || a.i - c.i);
    for (const k of kids) {
      if (k.n.nodeType === 3) { if (paint) g += textOf(k.n, cs, b); }
      else if (k.n.nodeType === 1) { const t = k.n.tagName.toLowerCase(); if (!['script', 'style', 'br', 'defs'].includes(t)) g += walk(k.n, depth + 1); }
    }
  }
  if (!g) return '';
  // wrapper attributes
  let at = `id="${tag === 'svg' || tag === 'img' ? id + '_g' : id}"`;
  if (rec.protected) at += ` data-protected="true"`;
  if (e.hasAttribute('data-pz')) at += ` data-pz="${esc(e.getAttribute('data-pz'))}"`;
  const op = parseFloat(cs.opacity); if (op < 1) at += ` opacity="${op}"`;
  if (cs.mixBlendMode !== 'normal') at += ` style="mix-blend-mode:${cs.mixBlendMode}"`;
  const T = tfm.get(e);
  if (T) {
    const m = T.m.match(/matrix\(([^)]+)\)/)[1].split(',').map(parseFloat); const o = T.o.split(' ').map(parseFloat);
    const ox = b.x + o[0] * PT, oy = b.y + o[1] * PT;
    at += ` transform="translate(${ox.toFixed(2)} ${oy.toFixed(2)}) matrix(${m[0]} ${m[1]} ${m[2]} ${m[3]} ${(m[4] * PT).toFixed(2)} ${(m[5] * PT).toFixed(2)}) translate(${(-ox).toFixed(2)} ${(-oy).toFixed(2)})"`; rec.rotation_deg = +(Math.atan2(m[1], m[0]) * 180 / Math.PI).toFixed(2);
  }
  let clip = '';
  if (cs.overflow !== 'visible' && tag !== 'svg' && tag !== 'img') { const cid = 'c' + (++uid); defs.push(`<clipPath id="${cid}"><rect x="${b.x.toFixed(2)}" y="${b.y.toFixed(2)}" width="${b.w.toFixed(2)}" height="${b.h.toFixed(2)}"/></clipPath>`); clip = ` clip-path="url(#${cid})"`; }
  return `<g ${at}${clip}>${g}</g>`;
}

const body = walk(page, 0);
tfm.forEach((v, e) => e.style.removeProperty('transform'));
return { body, defs: defs.join(''), assets, layout, notes, grains, tfm: tfm.size };
}
