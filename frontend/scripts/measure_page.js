/* Layout evidence for the frontend skill. Runs inside the page. */
(() => {
  if (window.__mySkillsMeasure) return;

  const TEXT_LIMIT = 160;
  const INTERACTIVE = 'a,button,input,select,textarea,summary,[role="button"],[role="link"],[role="tab"],[role="checkbox"],[role="radio"],[role="switch"],[contenteditable="true"]';
  const TARGETS = 'button,input,select,textarea,[role="button"],[role="checkbox"],[role="radio"],[role="switch"]';

  const clamp = (n, low, high) => Math.min(high, Math.max(low, n));
  const px = (n) => Math.round(n * 100) / 100;
  const rounded = (n) => Math.round(n * 2) / 2;

  const canvas = document.createElement('canvas').getContext('2d');

  function parseColor(value) {
    if (!value || value === 'transparent') return null;
    const rgb = value.match(/rgba?\(([^)]+)\)/);
    if (rgb) {
      const parts = rgb[1].split(',').map((part) => parseFloat(part));
      if (parts.length < 3 || parts.some((part) => Number.isNaN(part))) return null;
      return { r: parts[0], g: parts[1], b: parts[2], a: parts.length > 3 ? parts[3] : 1 };
    }
    const srgb = value.match(/color\(srgb\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)(?:\s*\/\s*([\d.]+))?\)/);
    if (srgb) {
      return {
        r: parseFloat(srgb[1]) * 255,
        g: parseFloat(srgb[2]) * 255,
        b: parseFloat(srgb[3]) * 255,
        a: srgb[4] === undefined ? 1 : parseFloat(srgb[4]),
      };
    }
    canvas.clearRect(0, 0, 1, 1);
    canvas.fillStyle = '#000';
    canvas.fillStyle = value;
    canvas.fillRect(0, 0, 1, 1);
    const data = canvas.getImageData(0, 0, 1, 1).data;
    if (data[3] === 0) return null;
    return { r: data[0], g: data[1], b: data[2], a: data[3] / 255 };
  }

  function hex(color) {
    const part = (n) => Math.round(clamp(n, 0, 255)).toString(16).padStart(2, '0');
    return `#${part(color.r)}${part(color.g)}${part(color.b)}`;
  }

  function colorText(color) {
    if (!color) return null;
    return color.a >= 0.999 ? hex(color) : `rgba(${color.r},${color.g},${color.b},${px(color.a)})`;
  }

  function blend(fg, bg) {
    const a = fg.a + bg.a * (1 - fg.a);
    if (a <= 0) return { r: 0, g: 0, b: 0, a: 0 };
    return {
      r: (fg.r * fg.a + bg.r * bg.a * (1 - fg.a)) / a,
      g: (fg.g * fg.a + bg.g * bg.a * (1 - fg.a)) / a,
      b: (fg.b * fg.a + bg.b * bg.a * (1 - fg.a)) / a,
      a,
    };
  }

  function luminance(color) {
    const channel = (value) => {
      const v = value / 255;
      return v <= 0.04045 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4);
    };
    return 0.2126 * channel(color.r) + 0.7152 * channel(color.g) + 0.0722 * channel(color.b);
  }

  function contrast(a, b) {
    const one = luminance(a);
    const two = luminance(b);
    return (Math.max(one, two) + 0.05) / (Math.min(one, two) + 0.05);
  }

  function lab(color) {
    const channel = (value) => {
      const v = value / 255;
      return v <= 0.04045 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4);
    };
    const r = channel(color.r);
    const g = channel(color.g);
    const b = channel(color.b);
    let x = (r * 0.4124 + g * 0.3576 + b * 0.1805) / 0.95047;
    let y = r * 0.2126 + g * 0.7152 + b * 0.0722;
    let z = (r * 0.0193 + g * 0.1192 + b * 0.9505) / 1.08883;
    const f = (t) => (t > 0.008856 ? Math.cbrt(t) : 7.787 * t + 16 / 116);
    x = f(x);
    y = f(y);
    z = f(z);
    return { L: 116 * y - 16, a: 500 * (x - y), b: 200 * (y - z) };
  }

  function deltaE(a, b) {
    const one = lab(a);
    const two = lab(b);
    return Math.sqrt((one.L - two.L) ** 2 + (one.a - two.a) ** 2 + (one.b - two.b) ** 2);
  }

  function effectiveBackground(element) {
    const stack = [];
    let reason = 'solid';
    let node = element;
    while (node && node.nodeType === 1) {
      const style = getComputedStyle(node);
      if (style.backgroundImage && style.backgroundImage !== 'none') {
        reason = 'image';
        break;
      }
      const color = parseColor(style.backgroundColor);
      if (color && color.a > 0.001) {
        stack.push(color);
        if (color.a >= 0.999) break;
      }
      if (Number(style.opacity) < 0.999) reason = 'opacity';
      node = node.parentElement;
    }
    let color = { r: 255, g: 255, b: 255, a: 1 };
    for (let index = stack.length - 1; index >= 0; index -= 1) {
      color = blend(stack[index], color);
    }
    return { color, reason };
  }

  function directText(element) {
    if (parseFloat(getComputedStyle(element).textIndent) < -100) return '';
    let text = '';
    for (const node of element.childNodes) {
      if (node.nodeType === Node.TEXT_NODE) text += ` ${node.nodeValue}`;
    }
    return text.replace(/\s+/g, ' ').trim().slice(0, TEXT_LIMIT);
  }

  function hasMediaBehind(element) {
    const rect = element.getBoundingClientRect();
    const area = rect.width * rect.height;
    if (area <= 0) return false;
    let node = element;
    while (node && node !== document.body) {
      for (const pseudo of ['::before', '::after']) {
        const style = getComputedStyle(node, pseudo);
        if (style.backgroundImage && style.backgroundImage !== 'none') return true;
      }
      for (const media of node.querySelectorAll('img, video, canvas, picture')) {
        const box = media.getBoundingClientRect();
        const width = Math.min(rect.right, box.right) - Math.max(rect.left, box.left);
        const height = Math.min(rect.bottom, box.bottom) - Math.max(rect.top, box.top);
        if (width > 0 && height > 0 && width * height > area * 0.5) return true;
      }
      node = node.parentElement;
    }
    return false;
  }

  function cssEscape(value) {
    if (window.CSS && CSS.escape) return CSS.escape(value);
    return String(value).replace(/[^a-zA-Z0-9_-]/g, '\\$&');
  }

  function uniqueSelector(selector) {
    try {
      return document.querySelectorAll(selector).length === 1;
    } catch {
      return false;
    }
  }

  function selectorFor(element) {
    const tag = element.tagName.toLowerCase();
    if (element.id && uniqueSelector(`#${cssEscape(element.id)}`)) {
      return `#${cssEscape(element.id)}`;
    }
    for (const attr of ['data-testid', 'data-test', 'data-qa']) {
      const value = element.getAttribute(attr);
      if (!value) continue;
      const escaped = value.replace(/\\/g, '\\\\').replace(/"/g, '\\"');
      const selector = `[${attr}="${escaped}"]`;
      if (uniqueSelector(selector)) return selector;
    }
    const classes = (element.getAttribute('class') || '').split(/\s+/).filter(Boolean).slice(0, 3);
    if (classes.length) {
      const selector = `${tag}.${classes.map(cssEscape).join('.')}`;
      if (selector.length <= 80 && uniqueSelector(selector)) return selector;
    }
    const parts = [];
    let node = element;
    while (node && node.nodeType === 1 && parts.length < 8) {
      if (node.id && uniqueSelector(`#${cssEscape(node.id)}`)) {
        parts.unshift(`#${cssEscape(node.id)}`);
        break;
      }
      const name = node.tagName.toLowerCase();
      let index = 1;
      let sibling = node.previousElementSibling;
      while (sibling) {
        index += 1;
        sibling = sibling.previousElementSibling;
      }
      parts.unshift(`${name}:nth-child(${index})`);
      if (uniqueSelector(parts.join(' > '))) break;
      node = node.parentElement;
    }
    return parts.join(' > ');
  }

  function snippetFor(element) {
    return (element.outerHTML || '').replace(/\s+/g, ' ').trim().slice(0, 220);
  }

  function roleOf(element) {
    const explicit = element.getAttribute('role');
    if (explicit) return explicit;
    const tag = element.tagName.toLowerCase();
    if (tag === 'a') return 'link';
    if (tag === 'button') return 'button';
    if (tag === 'input') return element.type === 'checkbox' ? 'checkbox' : 'textbox';
    if (tag === 'select') return 'combobox';
    if (tag === 'textarea') return 'textbox';
    if (tag === 'img') return 'img';
    if (/^h[1-6]$/.test(tag)) return 'heading';
    return tag;
  }

  function isVisible(element, style, rect) {
    if (style.display === 'none' || style.visibility === 'hidden' || Number(style.opacity) === 0) return false;
    if (style.position === 'absolute' && (style.clip !== 'auto' || style.clipPath !== 'none')) return false;
    if (rect.width < 2 || rect.height < 2) return false;
    const pageTop = rect.top + window.scrollY;
    const pageLeft = rect.left + window.scrollX;
    if (pageTop + rect.height < 0 || pageLeft + rect.width < 0) return false;
    if (pageTop > document.documentElement.scrollHeight + 100) return false;
    if (pageLeft > document.documentElement.scrollWidth + 100) return false;
    if (element.tagName === 'SCRIPT' || element.tagName === 'STYLE' || element.tagName === 'NOSCRIPT') return false;
    if (element.namespaceURI === 'http://www.w3.org/2000/svg' && element.tagName.toLowerCase() !== 'svg') return false;
    return true;
  }

  function almostClusters(items, tolerance = 3, minimum = 3) {
    const sorted = items.slice().sort((a, b) => a.value - b.value);
    const out = [];
    const seen = new Set();
    for (let start = 0; start < sorted.length; start += 1) {
      let end = start;
      while (end + 1 < sorted.length && sorted[end + 1].value - sorted[start].value <= tolerance) end += 1;
      const count = end - start + 1;
      if (count < minimum) continue;
      const spread = sorted[end].value - sorted[start].value;
      if (spread < 1) continue;
      const ids = sorted.slice(start, end + 1).map((item) => item.id);
      const key = ids.join(',');
      if (seen.has(key)) continue;
      seen.add(key);
      out.push({ items: sorted.slice(start, end + 1), spread });
    }
    return out;
  }

  window.__mySkillsMeasure = function measure(options = {}) {
    const maxElements = options.maxElements || 250;
    const scrollX = window.scrollX;
    const scrollY = window.scrollY;
    const all = Array.from(document.querySelectorAll('body *'));
    const raw = [];
    const seen = new Set();

    for (const [domIndex, element] of all.entries()) {
      if (seen.has(element)) continue;
      seen.add(element);
      const style = getComputedStyle(element);
      const rect = element.getBoundingClientRect();
      if (!isVisible(element, style, rect)) continue;
      if (element === document.body || element === document.documentElement) continue;

      const interactive = element.matches(INTERACTIVE);
      const text = directText(element);
      const ownBackground = parseColor(style.backgroundColor);
      const borderWidth = parseFloat(style.borderTopWidth) || 0;
      const painted = (ownBackground && ownBackground.a > 0.01)
        || (style.backgroundImage && style.backgroundImage !== 'none')
        || borderWidth > 0
        || (parseFloat(style.borderTopLeftRadius) || 0) > 0
        || (style.boxShadow && style.boxShadow !== 'none');
      const layout = (style.display.includes('flex') || style.display.includes('grid') || style.display === 'block')
        && element.children.length >= 2
        && rect.width > 120 && rect.height > 40;

      if (!text && !interactive && !painted && !layout) continue;
      raw.push({
        element, style, rect, text, interactive, painted, layout, domIndex,
        priority: interactive || text ? 0 : painted ? 1 : 2,
      });
    }

    if (raw.length > maxElements) {
      raw.sort((a, b) => a.priority - b.priority || a.domIndex - b.domIndex);
      raw.length = maxElements;
      raw.sort((a, b) => a.domIndex - b.domIndex);
    }

    const elements = [];
    const byElement = new WeakMap();
    for (const item of raw) {
      const id = `e${elements.length + 1}`;
      const background = effectiveBackground(item.element);
      const style = item.style;
      const borderWidth = parseFloat(style.borderTopWidth) || 0;
      const entry = {
        id,
        tag: item.element.tagName.toLowerCase(),
        role: roleOf(item.element),
        interactive: item.interactive,
        text: item.text,
        selector: selectorFor(item.element),
        snippet: snippetFor(item.element),
        rect: {
          x: px(item.rect.left + scrollX),
          y: px(item.rect.top + scrollY),
          w: px(item.rect.width),
          h: px(item.rect.height),
        },
        parent: null,
        style: {
          display: style.display,
          position: style.position,
          font_size: parseFloat(style.fontSize) || null,
          font_weight: parseInt(style.fontWeight, 10) || null,
          line_height: style.lineHeight === 'normal' ? null : parseFloat(style.lineHeight) || null,
          font_family: (style.fontFamily || '').split(',')[0].replace(/["']/g, '').trim() || null,
          color: colorText(parseColor(style.color)),
          background: background.color ? hex(background.color) : null,
          background_confidence: background.reason,
          surface: colorText(parseColor(style.backgroundColor)),
          border_color: borderWidth > 0 ? colorText(parseColor(style.borderTopColor)) : null,
          border_width: px(borderWidth),
          border_radius: px(parseFloat(style.borderTopLeftRadius) || 0),
          padding: {
            top: px(parseFloat(style.paddingTop) || 0),
            right: px(parseFloat(style.paddingRight) || 0),
            bottom: px(parseFloat(style.paddingBottom) || 0),
            left: px(parseFloat(style.paddingLeft) || 0),
          },
          gap: {
            row: px(parseFloat(style.rowGap) || 0),
            column: px(parseFloat(style.columnGap) || 0),
          },
          opacity: Number(style.opacity),
        },
      };
      byElement.set(item.element, { id, entry });
      elements.push({ item, entry });
    }

    for (const { item, entry } of elements) {
      let parent = item.element.parentElement;
      while (parent && !byElement.has(parent)) parent = parent.parentElement;
      entry.parent = parent ? byElement.get(parent).id : null;
    }

    const publicElements = elements.map(({ entry }) => entry);
    const flags = [];
    const paletteMap = new Map();
    const typeCounts = new Map();
    const weightCounts = new Map();

    function addPalette(value, role, id) {
      const color = parseColor(value);
      if (!color || color.a < 0.5) return;
      const key = hex(color);
      const record = paletteMap.get(key) || { hex: key, color, count: 0, roles: new Set(), ids: [] };
      record.count += 1;
      record.roles.add(role);
      if (record.ids.length < 3 && !record.ids.includes(id)) record.ids.push(id);
      paletteMap.set(key, record);
    }

    for (const { item, entry } of elements) {
      if (entry.text) addPalette(entry.style.color, 'text', entry.id);
      addPalette(entry.style.surface, 'background', entry.id);
      addPalette(entry.style.border_color, 'border', entry.id);
      if (entry.text && entry.style.font_size) {
        const size = Math.round(entry.style.font_size * 10) / 10;
        typeCounts.set(size, (typeCounts.get(size) || 0) + 1);
        if (entry.style.font_weight) {
          weightCounts.set(entry.style.font_weight, (weightCounts.get(entry.style.font_weight) || 0) + 1);
        }
      }
    }

    const palette = Array.from(paletteMap.values())
      .sort((a, b) => b.count - a.count)
      .slice(0, 20)
      .map((record) => ({
        hex: record.hex,
        count: record.count,
        roles: Array.from(record.roles).sort(),
        element_ids: record.ids,
      }));

    for (let i = 0; i < palette.length; i += 1) {
      for (let j = i + 1; j < palette.length; j += 1) {
        if (palette[i].count < 2 || palette[j].count < 2) continue;
        if (!palette[i].roles.some((role) => palette[j].roles.includes(role))) continue;
        const distance = deltaE(
          { r: parseInt(palette[i].hex.slice(1, 3), 16), g: parseInt(palette[i].hex.slice(3, 5), 16), b: parseInt(palette[i].hex.slice(5, 7), 16), a: 1 },
          { r: parseInt(palette[j].hex.slice(1, 3), 16), g: parseInt(palette[j].hex.slice(3, 5), 16), b: parseInt(palette[j].hex.slice(5, 7), 16), a: 1 },
        );
        if (distance >= 3) continue;
        flags.push({
          kind: 'near_duplicate_color',
          confidence: clamp(0.9 - distance * 0.1, 0.6, 0.9),
          element_ids: [...new Set([...palette[i].element_ids, ...palette[j].element_ids])].slice(0, 4),
          evidence: { colors: [palette[i].hex, palette[j].hex], delta_e: px(distance) },
          message: `${palette[i].hex} and ${palette[j].hex} are visually close`,
        });
      }
    }

    const typeScale = Array.from(typeCounts.entries())
      .sort((a, b) => b[1] - a[1] || a[0] - b[0])
      .slice(0, 12)
      .map(([size, count]) => ({ px: size, count }));
    const weights = Array.from(weightCounts.entries())
      .sort((a, b) => b[1] - a[1])
      .map(([weight, count]) => ({ weight, count }));

    const children = new Map();
    for (const { item, entry } of elements) {
      if (!entry.parent) continue;
      if (!children.has(entry.parent)) children.set(entry.parent, []);
      children.get(entry.parent).push({ item, entry });
    }

    const gaps = [];
    const paddingValues = [];
    for (const { entry } of elements) {
      for (const side of ['top', 'right', 'bottom', 'left']) {
        if (entry.style.padding[side] > 0) paddingValues.push(entry.style.padding[side]);
      }
    }
    const paddingCounts = new Map();
    for (const value of paddingValues) {
      const key = rounded(value);
      paddingCounts.set(key, (paddingCounts.get(key) || 0) + 1);
    }
    const paddingSummary = Array.from(paddingCounts.entries())
      .sort((a, b) => b[1] - a[1] || a[0] - b[0])
      .slice(0, 12)
      .map(([px, count]) => ({ px, count }));

    const gapKeys = new Set();
    function addGap(parentId, a, b, axis) {
      const key = `${parentId}:${axis}:${a.id}:${b.id}`;
      if (gapKeys.has(key)) return;
      gapKeys.add(key);
      const value = axis === 'y'
        ? b.rect.y - (a.rect.y + a.rect.h)
        : b.rect.x - (a.rect.x + a.rect.w);
      if (value <= 0.5 || value > 200) return;
      gaps.push({ parent: parentId, a: a.id, b: b.id, axis, px: px(value), value });
    }

    for (const [parentId, kids] of children) {
      const usable = kids.filter(({ entry }) => !entry.style.display.includes('inline')).slice(0, 12);
      const byY = usable.slice().sort((a, b) => a.entry.rect.y - b.entry.rect.y || a.entry.rect.x - b.entry.rect.x);
      for (let index = 0; index < byY.length - 1; index += 1) {
        const a = byY[index].entry;
        const b = byY[index + 1].entry;
        const overlap = Math.min(a.rect.x + a.rect.w, b.rect.x + b.rect.w) - Math.max(a.rect.x, b.rect.x);
        if (overlap > Math.min(a.rect.w, b.rect.w) * 0.5) addGap(parentId, a, b, 'y');
      }
      const byX = usable.slice().sort((a, b) => a.entry.rect.x - b.entry.rect.x || a.entry.rect.y - b.entry.rect.y);
      for (let index = 0; index < byX.length - 1; index += 1) {
        const a = byX[index].entry;
        const b = byX[index + 1].entry;
        const overlap = Math.min(a.rect.y + a.rect.h, b.rect.y + b.rect.h) - Math.max(a.rect.y, b.rect.y);
        if (overlap > Math.min(a.rect.h, b.rect.h) * 0.5) addGap(parentId, a, b, 'x');
      }

      const localPadding = new Map();
      const paddingSeen = new Set();
      const childById = new Map(kids.map(({ entry }) => [entry.id, entry]));
      for (const { item, entry } of kids) {
        for (const side of ['top', 'right', 'bottom', 'left']) {
          const value = entry.style.padding[side];
          if (value <= 0) continue;
          const groupKey = `${entry.tag}:${entry.role}:${side}`;
          if (!localPadding.has(groupKey)) localPadding.set(groupKey, new Map());
          const group = localPadding.get(groupKey);
          const key = rounded(value);
          const record = group.get(key) || { value: key, count: 0, ids: [], tokens: new Set() };
          record.count += 1;
          if (record.ids.length < 3 && !record.ids.includes(entry.id)) record.ids.push(entry.id);
          for (const token of item.element.classList) record.tokens.add(token);
          group.set(key, record);
        }
      }
      for (const group of localPadding.values()) {
        const values = Array.from(group.values()).sort((a, b) => b.count - a.count || a.value - b.value);
        for (let i = 0; i < values.length; i += 1) {
          for (let j = i + 1; j < values.length; j += 1) {
            if (![...values[i].tokens].some((token) => values[j].tokens.has(token))) continue;
            const one = childById.get(values[i].ids[0]);
            const two = childById.get(values[j].ids[0]);
            if (!one || !two) continue;
            const vertical = Math.min(one.rect.y + one.rect.h, two.rect.y + two.rect.h) - Math.max(one.rect.y, two.rect.y);
            const horizontal = Math.min(one.rect.x + one.rect.w, two.rect.x + two.rect.w) - Math.max(one.rect.x, two.rect.x);
            if (vertical <= Math.min(one.rect.h, two.rect.h) * 0.5
              && horizontal <= Math.min(one.rect.w, two.rect.w) * 0.5) continue;
            const difference = Math.abs(values[i].value - values[j].value);
            if (difference <= 0 || difference > 2) continue;
            const ids = [...new Set([...values[i].ids, ...values[j].ids])].slice(0, 4);
            const seenKey = `${ids.slice().sort().join(',')}:${[values[i].value, values[j].value].sort().join(',')}`;
            if (paddingSeen.has(seenKey)) continue;
            paddingSeen.add(seenKey);
            flags.push({
              kind: 'near_duplicate_padding',
              confidence: 0.6,
              element_ids: ids,
              evidence: { parent: parentId, values_px: [values[i].value, values[j].value], counts: [values[i].count, values[j].count] },
              message: `${values[i].value}px and ${values[j].value}px padding on siblings`,
            });
          }
        }
      }
    }

    const gapCounts = new Map();
    for (const gap of gaps) {
      const key = rounded(gap.value);
      const record = gapCounts.get(key) || { value: key, count: 0, examples: [] };
      record.count += 1;
      if (record.examples.length < 3) record.examples.push(gap);
      gapCounts.set(key, record);
    }
    const gapValues = Array.from(gapCounts.values()).sort((a, b) => b.count - a.count || a.value - b.value);

    const sortedGaps = gapValues.slice().sort((a, b) => a.value - b.value);
    let spacingGroup = [];
    const flushSpacing = () => {
      if (spacingGroup.length !== 2) return;
      const [a, b] = spacingGroup;
      flags.push({
        kind: 'near_duplicate_spacing',
        confidence: 0.65,
        element_ids: [...new Set([
          ...a.examples.flatMap((gap) => [gap.a, gap.b]),
          ...b.examples.flatMap((gap) => [gap.a, gap.b]),
        ])].slice(0, 4),
        evidence: { values_px: [a.value, b.value], counts: [a.count, b.count] },
        message: `${a.value}px and ${b.value}px spacing both repeat`,
      });
    };
    let previousGap = null;
    for (const gap of sortedGaps) {
      if (gap.count < 2 || gap.value < 4) {
        flushSpacing();
        spacingGroup = [];
        previousGap = null;
        continue;
      }
      if (previousGap !== null && gap.value - previousGap <= 1) {
        spacingGroup.push(gap);
      } else {
        flushSpacing();
        spacingGroup = [gap];
      }
      previousGap = gap.value;
    }
    flushSpacing();

    const alignment = [];
    const aligned = new Set();
    for (const [parentId, kids] of children) {
      const usable = kids.filter(({ entry }) => !entry.style.display.includes('inline')).slice(0, 32);
      const groups = new Map();
      for (const kid of usable) {
        const key = `${kid.entry.tag}:${kid.entry.role}`;
        if (!groups.has(key)) groups.set(key, []);
        groups.get(key).push(kid);
      }
      for (const group of groups.values()) {
        if (group.length < 3) continue;
        const byId = new Map(group.map(({ entry }) => [entry.id, entry]));
        const edges = { left: [], right: [], center: [] };
        for (const { entry } of group) {
          edges.left.push({ id: entry.id, value: entry.rect.x });
          edges.right.push({ id: entry.id, value: entry.rect.x + entry.rect.w });
          edges.center.push({ id: entry.id, value: entry.rect.x + entry.rect.w / 2 });
        }
        for (const [edge, items] of Object.entries(edges)) {
          for (const cluster of almostClusters(items)) {
            const ids = cluster.items.map((item) => item.id);
            const widths = ids.map((id) => byId.get(id).rect.w);
            if (Math.max(...widths) - Math.min(...widths) > 2) continue;
            const key = ids.slice().sort().join(',');
            alignment.push({ parent: parentId, edge, spread_px: px(cluster.spread), element_ids: ids });
            if (aligned.has(key)) continue;
            if (edge !== 'center') {
              const centers = ids.map((id) => {
                const entry = byId.get(id);
                return entry.rect.x + entry.rect.w / 2;
              });
              if (Math.max(...centers) - Math.min(...centers) < 1) continue;
            }
            aligned.add(key);
            flags.push({
              kind: 'alignment_offset',
              confidence: clamp(0.55 + cluster.spread * 0.08, 0.55, 0.8),
              element_ids: ids.slice(0, 4),
              evidence: { edge, spread_px: px(cluster.spread) },
              message: `${edge} edges differ by ${px(cluster.spread)}px`,
            });
          }
        }
      }
    }

    const contrastGroups = new Map();
    for (const { item, entry } of elements) {
      if (!entry.text || !entry.style.font_size) continue;
      if (item.element.closest('[disabled],[aria-disabled="true"]')) continue;
      if (hasMediaBehind(item.element)) continue;
      const foreground = parseColor(entry.style.color);
      const background = parseColor(entry.style.background);
      if (!foreground || !background) continue;
      if (entry.style.background_confidence !== 'solid' || entry.style.opacity < 0.95) continue;
      const fg = foreground.a >= 0.999 ? foreground : blend(foreground, background);
      const ratio = contrast(fg, background);
      const large = entry.style.font_size >= 24
        || (entry.style.font_size >= 18.66 && entry.style.font_weight >= 700);
      const required = large ? 3 : 4.5;
      if (ratio >= required - 0.05) continue;
      if (ratio < 1.2) {
        const textLum = luminance(fg);
        const backdropLum = luminance(background);
        if ((textLum > 0.9 && backdropLum > 0.9)
          || (textLum < 0.1 && backdropLum < 0.1)) continue;
      }
      const foregroundText = colorText(foreground);
      const key = `${foregroundText}|${entry.style.background}|${required}`;
      const record = contrastGroups.get(key) || {
        foreground: foregroundText,
        background: entry.style.background,
        ratio: px(ratio),
        required,
        count: 0,
        ids: [],
        sizes: new Set(),
      };
      record.count += 1;
      if (record.ids.length < 4) record.ids.push(entry.id);
      record.sizes.add(entry.style.font_size);
      contrastGroups.set(key, record);
    }
    for (const record of contrastGroups.values()) {
      flags.push({
        kind: 'low_contrast',
        confidence: 0.9,
        element_ids: record.ids,
        evidence: {
          ratio: record.ratio,
          required: record.required,
          foreground: record.foreground,
          background: record.background,
          count: record.count,
          font_sizes_px: Array.from(record.sizes).sort((a, b) => a - b),
        },
        message: `${record.ratio}:1 contrast, needs ${record.required}:1${record.count > 1 ? ` (${record.count} elements)` : ''}`,
      });
    }

    for (const { item, entry } of elements) {
      if (!entry.text) continue;
      const style = item.style;
      if (style.textOverflow === 'ellipsis') continue;
      if ((style.webkitLineClamp && style.webkitLineClamp !== 'none')
        || (style.lineClamp && style.lineClamp !== 'none')) continue;
      const maxHeightSet = style.maxHeight !== 'none' && parseFloat(style.maxHeight) > 0;
      if (style.whiteSpace === 'nowrap'
        && item.element.scrollWidth > item.element.clientWidth * 4) continue;
      if (item.element.scrollWidth > item.element.clientWidth + 1
        && ['hidden', 'clip'].includes(style.overflowX)
        && item.element.clientWidth > 0) {
        flags.push({
          kind: 'text_clipped',
          confidence: 0.9,
          element_ids: [entry.id],
          evidence: { axis: 'x', client: item.element.clientWidth, scroll: item.element.scrollWidth },
          message: 'text is clipped horizontally',
        });
      }
      if (!maxHeightSet
        && item.element.scrollHeight > item.element.clientHeight + 1
        && ['hidden', 'clip'].includes(style.overflowY)
        && item.element.clientHeight > 0) {
        flags.push({
          kind: 'text_clipped',
          confidence: 0.9,
          element_ids: [entry.id],
          evidence: { axis: 'y', client: item.element.clientHeight, scroll: item.element.scrollHeight },
          message: 'text is clipped vertically',
        });
      }
    }

    if (window.innerWidth <= 500) {
      const touchGroups = new Map();
      for (const { item, entry } of elements) {
        if (!entry.interactive || !item.element.matches(TARGETS)) continue;
        if (entry.rect.w >= 24 && entry.rect.h >= 24) continue;
        const key = `${entry.rect.w}x${entry.rect.h}`;
        const record = touchGroups.get(key) || { w: entry.rect.w, h: entry.rect.h, count: 0, ids: [] };
        record.count += 1;
        if (record.ids.length < 4) record.ids.push(entry.id);
        touchGroups.set(key, record);
      }
      for (const record of touchGroups.values()) {
        flags.push({
          kind: 'small_touch_target',
          confidence: 0.8,
          element_ids: record.ids,
          evidence: { width_px: record.w, height_px: record.h, minimum_px: 24, count: record.count },
          message: `${record.w}x${record.h}px touch target${record.count > 1 ? ` (${record.count} elements)` : ''}`,
        });
      }
    }

    const pageOverflow = document.documentElement.scrollWidth > window.innerWidth + 1;
    const overflowIds = elements
      .filter(({ entry }) => entry.rect.x + entry.rect.w > window.innerWidth + 1)
      .sort((a, b) => (b.entry.rect.x + b.entry.rect.w) - (a.entry.rect.x + a.entry.rect.w))
      .slice(0, 3)
      .map(({ entry }) => entry.id);
    if (pageOverflow) {
      flags.push({
        kind: 'horizontal_overflow',
        confidence: 0.95,
        element_ids: overflowIds,
        evidence: { scroll_width: document.documentElement.scrollWidth, viewport_width: window.innerWidth },
        message: 'page scrolls horizontally',
      });
    }

    const deduped = [];
    const flagKeys = new Set();
    for (const flag of flags) {
      const key = `${flag.kind}:${flag.element_ids.join(',')}:${JSON.stringify(flag.evidence)}`;
      if (flagKeys.has(key)) continue;
      flagKeys.add(key);
      deduped.push(flag);
    }
    deduped.sort((a, b) => b.confidence - a.confidence);
    const elementById = new Map(publicElements.map((element) => [element.id, element]));
    const finalFlags = deduped.slice(0, 24).map((flag, index) => {
      const ids = flag.element_ids || [];
      return {
        ...flag,
        id: `f${index + 1}`,
        selectors: ids.map((id) => elementById.get(id)?.selector).filter(Boolean),
        snippet: ids.length ? elementById.get(ids[0])?.snippet || null : null,
      };
    });

    const byKind = {};
    for (const flag of finalFlags) byKind[flag.kind] = (byKind[flag.kind] || 0) + 1;

    return {
      schema: 'my-skills/frontend/measure@1',
      url: location.href,
      title: document.title,
      viewport: { width: window.innerWidth, height: window.innerHeight, dpr: window.devicePixelRatio },
      page: {
        scroll_width: document.documentElement.scrollWidth,
        scroll_height: document.documentElement.scrollHeight,
        overflow_x: pageOverflow,
      },
      elements: publicElements,
      palette,
      type_scale: typeScale,
      font_weights: weights,
      spacing: {
        gaps: gaps.slice(0, 60).map((gap) => ({ parent: gap.parent, a: gap.a, b: gap.b, axis: gap.axis, px: gap.px })),
        values: gapValues.slice(0, 12).map((value) => ({ px: value.value, count: value.count })),
        paddings: paddingSummary,
      },
      alignment: alignment.slice(0, 20),
      flags: finalFlags,
      summary: { elements: publicElements.length, flags: finalFlags.length, by_kind: byKind },
    };
  };

  window.__mySkillsAnnotate = function annotate(data) {
    window.__mySkillsClearAnnotation();
    const elements = new Map((data.elements || []).map((element) => [element.id, element]));
    const root = document.documentElement;
    const layer = document.createElement('div');
    layer.id = '__my_skills_overlay';
    layer.style.cssText = `position:absolute;left:0;top:0;width:${root.scrollWidth}px;height:${root.scrollHeight}px;z-index:2147483647;pointer-events:none;`;
    for (const flag of data.flags || []) {
      const ids = (flag.element_ids || []).filter((id) => elements.has(id));
      if (!ids.length) continue;
      const color = flag.confidence >= 0.75 ? '#e11d48' : '#f59e0b';
      ids.forEach((id, index) => {
        const rect = elements.get(id).rect;
        const box = document.createElement('div');
        box.style.cssText = `position:absolute;left:${rect.x}px;top:${rect.y}px;width:${Math.max(1, rect.w)}px;height:${Math.max(1, rect.h)}px;border:2px solid ${color};box-sizing:border-box;`;
        layer.appendChild(box);
        if (index === 0) {
          const label = document.createElement('div');
          label.textContent = flag.id.toUpperCase();
          label.style.cssText = `position:absolute;left:${rect.x}px;top:${rect.y >= 18 ? rect.y - 16 : rect.y + 2}px;background:${color};color:#fff;font:600 11px/14px ui-monospace,monospace;padding:1px 4px;white-space:nowrap;`;
          layer.appendChild(label);
        }
      });
    }
    root.appendChild(layer);
    return layer.children.length / 2;
  };

  window.__mySkillsClearAnnotation = function clearAnnotation() {
    const existing = document.getElementById('__my_skills_overlay');
    if (existing) existing.remove();
  };
})();
