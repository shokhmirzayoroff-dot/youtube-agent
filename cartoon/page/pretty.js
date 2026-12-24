// Pretty adult woman / soft man for the emotional video (hum units: feet y=0, head centre y≈-190, R=21)
(function () {
  const F = (v) => (+v).toFixed(1);
  function shade(c, k) { const n = parseInt(c.slice(1), 16); let r = n >> 16, g = (n >> 8) & 255, b = n & 255; const f = (x) => Math.max(0, Math.min(255, Math.round(k < 0 ? x * (1 + k) : x + (255 - x) * k))); return '#' + ((1 << 24) + (f(r) << 16) + (f(g) << 8) + f(b)).toString(16).slice(1); }
  function arm(sx, sy, a1, a2, l1, l2, col, w, skin) {
    const r1 = a1 * Math.PI / 180, ex = sx + Math.sin(r1) * l1, ey = sy + Math.cos(r1) * l1, r2 = (a1 + a2) * Math.PI / 180, hx = ex + Math.sin(r2) * l2, hy = ey + Math.cos(r2) * l2;
    return { s: `<path d="M${F(sx)},${F(sy)} L${F(ex)},${F(ey)} L${F(hx)},${F(hy)}" stroke="${col}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/><ellipse cx="${F(hx)}" cy="${F(hy)}" rx="${F(w * 0.42)}" ry="${F(w * 0.5)}" fill="${skin}"/>`, hx, hy };
  }
  window.prettyW = function (o) {
    const skin = o.skin || '#f3cba5', hc = o.hairCol || '#3a2216', top = o.top || '#b5655a', sk = o.skirt || top, man = !!o.man;
    const R = 21, hy = -190 + (o.cover ? 3 : 0), hx = (o.tilt || 0) * 0.15;
    const blink = o.blink, ex = o.expr || 'soft';
    let s = `<ellipse cx="0" cy="2" rx="36" ry="6" fill="#000" opacity="0.2"/>`;
    const sit = !!o.sit;
    const hair = o.hair || 'long';
    if (hair === 'long' && !man) s += `<path d="M${hx - 24},${hy - 4} Q${hx - 30},${hy + 30} ${hx - 26},${hy + 50} Q${hx - 20},${hy + 56} ${hx - 10},${hy + 50} L${hx + 10},${hy + 50} Q${hx + 20},${hy + 56} ${hx + 26},${hy + 50} Q${hx + 30},${hy + 30} ${hx + 24},${hy - 4} Z" fill="${hc}"/>`;
    if (hair === 'scarf') s += `<path d="M${hx - 26},${hy - 6} Q${hx - 30},${hy + 30} ${hx - 22},${hy + 40} L${hx + 22},${hy + 40} Q${hx + 30},${hy + 30} ${hx + 26},${hy - 6} Z" fill="${o.scarf}"/>`;
    // ---- legs / dress ----
    if (man) {
      const pc = o.pants || '#3a3f4e';
      if (sit) s += `<path d="M-10,-92 L-12,-84 L-30,-82 L-30,-4 M10,-92 L12,-84 L30,-82 L30,-4" stroke="${pc}" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`;
      else s += `<path d="M-9,-96 L-10,-6 M9,-96 L10,-6" stroke="${pc}" stroke-width="16" stroke-linecap="round"/>`;
      s += `<ellipse cx="${sit ? -31 : -12}" cy="-2" rx="12" ry="6" fill="#2a1d16"/><ellipse cx="${sit ? 31 : 12}" cy="-2" rx="12" ry="6" fill="#2a1d16"/>`;
      s += `<path d="M-21,-158 Q-23,-162 -12,-165 L12,-165 Q23,-162 21,-158 L23,-90 Q0,-84 -23,-90 Z" fill="${top}"/>`;
      s += `<path d="M-7,-165 L0,-152 L7,-165 Z" fill="${shade(top, 0.5)}"/>`;
      if (o.chapan) { s += `<path d="M-21,-158 L-5,-165 L-3,-90 L-23,-90 Z M21,-158 L5,-165 L3,-90 L23,-90 Z" fill="${o.chapan}"/>`; for (let k = 0; k < 4; k++) s += `<path d="M${-19 + k * 4},-158 L${-20 + k * 4},-92 M${19 - k * 4},-158 L${20 - k * 4},-92" stroke="${shade(o.chapan, 0.35)}" stroke-width="1.2" opacity=".7"/>`; s += `<path d="M-5,-165 L-3,-90 M5,-165 L3,-90" stroke="#d8b25a" stroke-width="2"/><rect x="-22" y="-112" width="44" height="5" fill="${o.belt || '#c9a24a'}"/>`; }
      if (o.robe) s += `<path d="M-21,-92 L-26,-8 L26,-8 L21,-92 Z" fill="${o.robe}"/><path d="M0,-92 L0,-8" stroke="${shade(o.robe, -0.25)}" stroke-width="1.5"/>`;
      if (o.apron) s += `<path d="M-15,-150 L15,-150 L19,-86 L-19,-86 Z" fill="#f2efe8"/><path d="M-15,-150 Q0,-160 15,-150" stroke="#f2efe8" stroke-width="2" fill="none"/><rect x="-8" y="-128" width="16" height="10" rx="2" fill="#e2ddd2"/>`;
      if (o.vest) s += `<path d="M-21,-158 L-9,-160 L-6,-90 L-23,-90 Z M21,-158 L9,-160 L6,-90 L23,-90 Z" fill="${o.vest}"/><rect x="-22" y="-128" width="44" height="5" fill="#e8e8d8" opacity=".9"/>`;
    } else {
      if (sit) { s += `<path d="M-16,-96 Q-40,-92 -40,-70 L-38,-10 L-22,-10 L-22,-64 Q-10,-72 0,-80 Z M16,-96 Q40,-92 40,-70 L38,-10 L22,-10 L22,-64 Q10,-72 0,-80 Z" fill="${sk}"/><ellipse cx="-31" cy="-3" rx="10" ry="5" fill="#5a2e2a"/><ellipse cx="31" cy="-3" rx="10" ry="5" fill="#5a2e2a"/>`; }
      else {
        s += `<ellipse cx="-9" cy="-3" rx="10" ry="5" fill="#5a2e2a"/><ellipse cx="9" cy="-3" rx="10" ry="5" fill="#5a2e2a"/>`;
        s += `<path d="M-15,-112 Q-24,-60 -32,-8 Q0,-2 32,-8 Q24,-60 15,-112 Z" fill="${sk}"/>`;
        // ikat (atlas) band near the hem + soft folds
        const b1 = o.band || shade(sk, 0.35), b2 = shade(sk, -0.25);
        s += `<path d="M-30,-26 Q0,-20 30,-26 L31,-14 Q0,-8 -31,-14 Z" fill="${b1}"/>`;
        let zz = `M-30,-20`; for (let i = 0; i <= 12; i++) zz += ` L${F(-30 + i * 5)},${i % 2 ? -24 : -16}`; s += `<path d="${zz}" stroke="${b2}" stroke-width="2.2" fill="none"/>`;
        s += `<path d="M-6,-100 Q-10,-60 -14,-30 M7,-100 Q11,-60 15,-30" stroke="${b2}" stroke-width="1.6" fill="none" opacity=".45"/>`;
      }
      // bodice
      s += `<path d="M-19,-158 Q-21,-163 -11,-166 L11,-166 Q21,-163 19,-158 L15,-112 Q0,-106 -15,-112 Z" fill="${top}"/>`;
      s += `<path d="M-8,-166 Q0,-156 8,-166" stroke="${shade(top, -0.3)}" stroke-width="2" fill="none"/>`;
      s += `<path d="M-15,-114 Q0,-108 15,-114" stroke="${shade(top, -0.3)}" stroke-width="3" fill="none"/>`;
    }
    // ---- arms ----
    const sl = o.sleeve || top;
    let arms = o.arms || { L: [8, -6], R: [-8, 6] };
    const cover = o.cover || 0;
    if (!cover) {
      const aL = arm(-17, -156, arms.L[0], arms.L[1], 33, 30, sl, 11, skin), aR = arm(17, -156, arms.R[0], arms.R[1], 33, 30, sl, 11, skin);
      s += aL.s + aR.s;
    }
    // ---- neck, hair back ----
    s += `<rect x="-5" y="${hy + 16}" width="10" height="${F(-166 - hy - 13)}" fill="${shade(skin, -0.08)}"/>`;
    s += `<rect x="-5" y="${hy + 16}" width="10" height="${F(-166 - hy - 13)}" fill="${shade(skin, -0.08)}"/>`;
    // ---- head ----
    const tg = `rotate(${o.tilt || 0},${hx},${hy + 20}) translate(${hx},${hy + 18}) scale(1.14) translate(${-hx},${-hy - 18})`;
    let h = `<path d="M${hx - 19},${hy - 4} Q${hx - 19},${hy - 23} ${hx},${hy - 23} Q${hx + 19},${hy - 23} ${hx + 19},${hy - 4} Q${hx + 18},${hy + 12} ${hx + 8},${hy + 19} Q${hx},${hy + 23} ${hx - 8},${hy + 19} Q${hx - 18},${hy + 12} ${hx - 19},${hy - 4} Z" fill="${skin}"/>`;
    if (man) h += `<ellipse cx="${hx - 19}" cy="${hy + 1}" rx="3.5" ry="5" fill="${skin}"/><ellipse cx="${hx + 19}" cy="${hy + 1}" rx="3.5" ry="5" fill="${skin}"/>`;
    // eyes
    const ey = hy + 1, eL = hx - 7.5, eR = hx + 7.5, INK = '#2a1714';
    const shut = blink || ex === 'cry' || ex === 'closed' || ex === 'peace';
    for (const [c, d] of [[eL, -1], [eR, 1]]) {
      if (shut) {
        if (ex === 'peace') h += `<path d="M${c - 4.5},${ey} Q${c},${ey - 3} ${c + 4.5},${ey}" stroke="${INK}" stroke-width="1.6" fill="none" stroke-linecap="round"/>`;
        else h += `<path d="M${c - 4.5},${ey - 0.5} Q${c},${ey + 3} ${c + 4.5},${ey - 0.5}" stroke="${INK}" stroke-width="1.7" fill="none" stroke-linecap="round"/>` + (man ? '' : [-3, 0, 3].map((q) => `<path d="M${c + q},${ey + 1.8 - Math.abs(q) * 0.2} l${q * 0.25},2.2" stroke="${INK}" stroke-width="0.9" stroke-linecap="round"/>`).join(''));
      } else {
        const dn = ex === 'sad' || ex === 'down' ? 1.2 : 0, lk = (o.look || 0) * 1.4;
        h += `<path d="M${c - 4.8},${ey} Q${c},${ey - 4.2 + dn} ${c + 4.8},${ey} Q${c},${ey + 3.4} ${c - 4.8},${ey} Z" fill="#fff"/>`;
        h += `<circle cx="${F(c + lk)}" cy="${F(ey + 0.3 + dn * 0.6)}" r="2.6" fill="#3a2418"/><circle cx="${F(c + lk)}" cy="${F(ey + 0.3 + dn * 0.6)}" r="1.4" fill="#120a08"/><circle cx="${F(c + lk + 0.9)}" cy="${F(ey - 0.8 + dn * 0.6)}" r="0.8" fill="#fff"/>`;
        h += `<path d="M${c - 5.2},${ey + 0.2} Q${c},${ey - 4.6 + dn} ${c + 5.2},${ey + 0.2}" stroke="${INK}" stroke-width="${man ? 1.3 : 1.8}" fill="none" stroke-linecap="round"/>`;
        if (!man) h += `<path d="M${c + d * 4.8},${ey - 0.6} l${d * 1.8},-1.6" stroke="${INK}" stroke-width="1.2" stroke-linecap="round"/>`;
      }
    }
    // brows
    const sad = ex === 'sad' || ex === 'cry' || ex === 'worry' || ex === 'down';
    const angry = ex === 'angry';
    for (const [c, d] of [[eL, -1], [eR, 1]]) {
      const inner = c - d * 4, outer = c + d * 5, yi = hy - 7 + (sad ? -1.6 : angry ? 2.2 : 0), yo = hy - 7 + (sad ? 1.2 : angry ? -1.4 : -0.6);
      h += `<path d="M${inner},${yi} Q${c},${hy - 8.5 + (sad ? -0.6 : 0)} ${outer},${yo}" stroke="${man ? '#2a1a12' : shade(hc, -0.1)}" stroke-width="${man ? 2.2 : 1.4}" fill="none" stroke-linecap="round"/>`;
    }
    // nose + blush + mouth
    h += `<path d="M${hx + 0.5},${hy + 3} q1.6,4 -0.8,5.2" stroke="${shade(skin, -0.28)}" stroke-width="1.1" fill="none" stroke-linecap="round"/>`;
    if (!man) h += `<ellipse cx="${hx - 11}" cy="${hy + 7.5}" rx="4" ry="2.3" fill="#f08f86" opacity="${ex === 'cry' ? 0.6 : 0.38}"/><ellipse cx="${hx + 11}" cy="${hy + 7.5}" rx="4" ry="2.3" fill="#f08f86" opacity="${ex === 'cry' ? 0.6 : 0.38}"/>`;
    if (man && o.beard) h += `<path d="M${hx - 18},${hy + 2} Q${hx - 16},${hy + 22} ${hx},${hy + 24} Q${hx + 16},${hy + 22} ${hx + 18},${hy + 2} Q${hx + 12},${hy + 14} ${hx},${hy + 15} Q${hx - 12},${hy + 14} ${hx - 18},${hy + 2} Z" fill="${o.beard}"/>`;
    if (man && o.mustache) h += `<path d="M${hx - 7},${hy + 11} Q${hx},${hy + 8} ${hx + 7},${hy + 11} Q${hx},${hy + 12.5} ${hx - 7},${hy + 11} Z" fill="${o.mustache}"/>`;
    const my = hy + 13.2, lip = man ? '#9a5a4a' : '#d0606a', t = o.talk || 0;
    if (t > 0.3) h += `<ellipse cx="${hx}" cy="${my + 0.6}" rx="${F(3 + t * 0.8)}" ry="${F(1.2 + t * 2.4)}" fill="#5a1e22"/>`;
    else if (ex === 'smile' || ex === 'soft' || ex === 'peace') h += `<path d="M${hx - 4},${my - 0.4} Q${hx},${my + 3.2} ${hx + 4},${my - 0.4} Q${hx},${my + 1.2} ${hx - 4},${my - 0.4} Z" fill="${lip}"/>`;
    else if (ex === 'laugh') h += `<path d="M${hx - 5.5},${my - 1} Q${hx},${my - 0.5} ${hx + 5.5},${my - 1} Q${hx},${my + 7} ${hx - 5.5},${my - 1} Z" fill="#5a1e22"/><path d="M${hx - 4},${my - 0.6} L${hx + 4},${my - 0.6} L${hx + 3.4},${my + 1} L${hx - 3.4},${my + 1} Z" fill="#fff"/>`;
    else if (ex === 'angry') h += `<path d="M${hx - 5},${my + 0.5} Q${hx},${my - 2.5} ${hx + 5},${my + 0.5} L${hx + 4},${my + 4} Q${hx},${my + 6} ${hx - 4},${my + 4} Z" fill="#5a1e22"/>`;
    else if (sad) h += `<path d="M${hx - 3.6},${my + 1.4} Q${hx},${my - 1} ${hx + 3.6},${my + 1.4} Q${hx},${my + 0.4} ${hx - 3.6},${my + 1.4} Z" fill="${lip}" stroke="${lip}" stroke-width="0.8"/>`;
    else h += `<path d="M${hx - 3.4},${my} Q${hx},${my + 1.4} ${hx + 3.4},${my}" stroke="${lip}" stroke-width="1.6" fill="none" stroke-linecap="round"/>`;
    // tears (soft, shiny)
    const tr = o.tears || 0;
    if (tr && !cover) for (const c of [eL, eR]) { const L = 4 + 12 * tr; h += `<path d="M${c - 1},${ey + 3} q-1.2,${L * 0.5} 0.4,${L}" stroke="#bfe6ff" stroke-width="1.6" fill="none" stroke-linecap="round" opacity=".95"/><ellipse cx="${c - 0.6}" cy="${ey + 4 + L}" rx="1.3" ry="1.8" fill="#d8f1ff"/><circle cx="${c - 1}" cy="${ey + 3.2 + L * 0.4}" r="0.5" fill="#fff"/>`; }
    // hair front / scarf front
    if (man) {
      if (hair === 'turban') h += `<path d="M${hx - 22},${hy - 6} Q${hx - 26},${hy - 34} ${hx},${hy - 36} Q${hx + 26},${hy - 34} ${hx + 22},${hy - 6} Q${hx},${hy - 14} ${hx - 22},${hy - 6} Z" fill="${o.turban || '#f2efe6'}"/>` + [0, 1, 2, 3].map((k) => `<path d="M${hx - 22 + k * 2},${hy - 9 - k * 6} Q${hx},${hy - 20 - k * 6} ${hx + 22 - k * 2},${hy - 9 - k * 6}" stroke="${shade(o.turban || '#f2efe6', -0.18)}" stroke-width="1.3" fill="none"/>`).join('') + `<circle cx="${hx + 2}" cy="${hy - 22}" r="3" fill="${o.jewel || '#2f8a9a'}"/><path d="M${hx + 2},${hy - 25} l-2,-8 l4,0 Z" fill="#f2efe6"/>`;
      else if (hair === 'panama') h += `<ellipse cx="${hx}" cy="${hy - 13}" rx="31" ry="6" fill="#e8dcb8"/><path d="M${hx - 16},${hy - 13} Q${hx - 16},${hy - 32} ${hx},${hy - 32} Q${hx + 16},${hy - 32} ${hx + 16},${hy - 13} Z" fill="#efe4c4"/><rect x="${hx - 16}" y="${hy - 18}" width="32" height="4" fill="#5a4a3a"/>`;
      else if (hair === 'police') h += `<path d="M${hx - 20},${hy - 8} Q${hx - 20},${hy - 22} ${hx},${hy - 24} Q${hx + 20},${hy - 22} ${hx + 20},${hy - 8} Z" fill="#3a4a5e"/><path d="M${hx - 24},${hy - 25} Q${hx},${hy - 34} ${hx + 24},${hy - 25} L${hx + 20},${hy - 18} L${hx - 20},${hy - 18} Z" fill="#46586e"/><rect x="${hx - 21}" y="${hy - 19}" width="42" height="5" fill="#c9a24a"/><path d="M${hx - 19},${hy - 9} Q${hx},${hy - 3} ${hx + 19},${hy - 9} L${hx + 17},${hy - 12} L${hx - 17},${hy - 12} Z" fill="#1a1e26"/><circle cx="${hx}" cy="${hy - 25}" r="3.4" fill="#e8c46a"/>`;
      else if (hair === 'doppi') h += `<path d="M${hx - 19},${hy - 9} Q${hx - 18},${hy - 24} ${hx},${hy - 25} Q${hx + 18},${hy - 24} ${hx + 19},${hy - 9} Z" fill="#1d1d24"/><path d="M${hx - 17},${hy - 12} L${hx + 17},${hy - 12}" stroke="#e8e8e8" stroke-width="1.4" stroke-dasharray="3 2.4"/>`;
      else h += `<path d="M${hx - 20},${hy - 2} Q${hx - 22},${hy - 26} ${hx},${hy - 26} Q${hx + 22},${hy - 26} ${hx + 20},${hy - 2} Q${hx + 16},${hy - 15} ${hx + 2},${hy - 15} Q${hx - 10},${hy - 13} ${hx - 20},${hy - 2} Z" fill="${hc}"/>`;
    } else if (hair === 'long') {
      h += `<path d="M${hx - 21},${hy + 14} Q${hx - 24},${hy - 22} ${hx},${hy - 25} Q${hx + 24},${hy - 22} ${hx + 21},${hy + 10} Q${hx + 17},${hy - 6} ${hx + 13},${hy - 12} Q${hx + 2},${hy - 6} ${hx - 10},${hy - 15} Q${hx - 16},${hy - 4} ${hx - 21},${hy + 14} Z" fill="${hc}"/>`;
      h += `<path d="M${hx - 6},${hy - 21} Q${hx + 6},${hy - 17} ${hx + 14},${hy - 9}" stroke="${shade(hc, 0.25)}" stroke-width="1.6" fill="none" opacity=".7"/>`;
      if (o.clip) h += `<circle cx="${hx + 15}" cy="${hy - 12}" r="2.2" fill="${o.clip}"/>`;
    } else if (hair === 'scarf') {
      const sc = o.scarf;
      h += `<path d="M${hx - 23},${hy + 16} Q${hx - 27},${hy - 28} ${hx},${hy - 28} Q${hx + 27},${hy - 28} ${hx + 23},${hy + 16} Q${hx + 21},${hy - 2} ${hx + 18},${hy - 12} Q${hx},${hy - 20} ${hx - 18},${hy - 12} Q${hx - 21},${hy - 2} ${hx - 23},${hy + 16} Z" fill="${sc}"/>`;
      h += `<path d="M${hx - 13},${hy - 14} Q${hx},${hy - 19} ${hx + 13},${hy - 14} Q${hx + 6},${hy - 11} ${hx},${hy - 12} Q${hx - 6},${hy - 11} ${hx - 13},${hy - 14} Z" fill="${hc}"/>`;
      for (let i = 0; i < 7; i++) h += `<circle cx="${F(hx - 19 + i * 6.3)}" cy="${F(hy - 24 + Math.abs(i - 3) * 1.6)}" r="1" fill="${shade(sc, 0.5)}"/>`;
      h += `<path d="M${hx - 20},${hy - 18} Q${hx},${hy - 31} ${hx + 20},${hy - 18}" stroke="${shade(sc, -0.25)}" stroke-width="1.2" fill="none"/>`;
    }
    s += `<g transform="${tg}">${h}</g>`;
    // scarf ends on the shoulder
    if (false) s += `<path d="M${hx + 16},${hy + 14} Q${hx + 26},${hy + 34} ${hx + 20},${hy + 50} L${hx + 13},${hy + 46} Q${hx + 17},${hy + 32} ${hx + 10},${hy + 18} Z" fill="${shade(o.scarf, -0.12)}"/>`;
    // ---- hands over the face (cover) ----
    if (cover) {
      const hy2 = hy - 3 + (1 - cover) * 60;
      for (const d of [-1, 1]) {
        const sx = d * 17, sy = -156, elx = d * 25, ely = -128, hx2 = hx + d * 6.5;
        s += `<path d="M${sx},${sy} L${elx},${ely} L${hx2 + d * 2},${hy2 + 10}" stroke="${sl}" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`;
        s += `<g transform="translate(${hx2},${hy2}) rotate(${d * -10}) scale(1.3)"><path d="M-6,-12 Q-7,-1 -5,9 Q0,13 5,9 Q7,-1 6,-12 Q0,-15 -6,-12 Z" fill="${skin}" stroke="${shade(skin, -0.22)}" stroke-width="0.9"/>` + [-3.6, -1.2, 1.2, 3.6].map((fx) => `<path d="M${fx},${-12 + Math.abs(fx) * 0.5} L${fx * 0.9},-3" stroke="${shade(skin, -0.2)}" stroke-width="0.8" stroke-linecap="round"/>`).join('') + `</g>`;
      }
      if (tr) for (const d of [-1, 1]) { const L = 5 + 12 * tr, cx = hx + d * 12.5; s += `<path d="M${cx},${hy + 8} q${d * 0.8},${L * 0.5} 0,${L}" stroke="#bfe6ff" stroke-width="1.6" fill="none" stroke-linecap="round"/><ellipse cx="${cx}" cy="${hy + 9 + L}" rx="1.3" ry="1.8" fill="#d8f1ff"/>`; }
    }
    // held prop on top (popcorn etc.)
    if (o.hold) s += o.hold;
    return s;
  };
})();
