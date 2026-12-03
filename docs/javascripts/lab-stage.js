/*
 * 实验页右侧：整台接线的三维模型，模型下方显示当前题号与仪器设置。
 *
 * 讲义里带 data-step（可带 data-variant）的行是锚点：滚动时取阅读线以上最近的一个，
 * 显示 LAB_DATA.steps 里对应的一步，并换成该步（或该分项）的接线模型。
 * 一步有多个分项（表格的各行、各个读数）时，模型下方出现切换按钮。
 * 没有 LAB_DATA 时右侧留空，只负责面板高度。
 */
(() => {
  'use strict';
  const stage = document.getElementById('lab-stage');
  const doc = document.querySelector('.lab-doc');
  if (!stage || !doc) return;

  const narrow = matchMedia('(max-width: 76.1875em)');
  const LAB = window.LAB_DATA;
  const mv = document.getElementById('lab-bench');
  const model = LAB && mv ? bench(LAB, mv, new URL('..', document.currentScript.src)) : null;

  // 宽屏：面板吸住之前（页顶还有标签栏）缩短一点，不超出窗口
  function fitHeight() {
    if (narrow.matches) { stage.style.height = ''; return; }
    const stickyTop = parseFloat(getComputedStyle(stage).top) || 0;
    const rect = stage.getBoundingClientRect();
    const h = rect.top <= stickyTop + 1 ? '' : Math.max(320, Math.round(innerHeight - (rect.top + scrollY) - 12)) + 'px';
    if (stage.style.height !== h) stage.style.height = h;
  }
  let ticking = false;
  function update() {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(() => { ticking = false; fitHeight(); if (model) model.follow(); });
  }
  addEventListener('scroll', update, {passive: true});
  addEventListener('resize', update);
  fitHeight();
  if (model) model.follow();

  function bench(LAB, mv, root) {
    const asset = path => new URL(path, root).href;
    const $ = id => document.getElementById(id);
    const btn = $('lab-top');
    const fileMode = location.protocol === 'file:';

    // ---------- 相机 ----------
    // dirty：用户动过视角。动过就不再随面板尺寸自动重摆，免得滚动、全屏时视角被拉回去
    let dirty = false;
    function setCamera({target, orbit, fov}) {
      const t = target.map(v => v + 'm').join(' ');
      const o = `${orbit[0]}deg ${orbit[1]}deg ${orbit[2]}m`;
      mv.setAttribute('camera-target', t);
      mv.setAttribute('camera-orbit', o);
      mv.setAttribute('field-of-view', fov + 'deg');
      // 用户拖动过之后属性值可能没变，直接赋值才能让相机回来
      if (customElements.get('model-viewer')) { mv.cameraTarget = t; mv.cameraOrbit = o; mv.fieldOfView = fov + 'deg'; }
    }
    // 面板偏竖时拉远相机，保证整台（或整块板子）横向放得下
    function fitted(cam) {
      const aspect = mv.clientWidth / Math.max(1, mv.clientHeight);
      const ratio = (cam.aspect || 1.45) / aspect;
      const k = cam.fitWidth ? Math.max(1, Math.min(2.1, ratio))
                             : Math.min(1.8, Math.max(1, Math.pow(ratio, 0.6)));
      return {...cam, orbit: [cam.orbit[0], cam.orbit[1], +(cam.orbit[2] * k).toFixed(3)]};
    }
    let top = LAB.defaultView === 'top';
    function applyCamera() {
      dirty = false;
      setCamera(fitted(top ? LAB.cameras.top : LAB.cameras.home));
    }
    function updateViewButton() {
      btn.setAttribute('aria-pressed', String(top));
      btn.lastElementChild.textContent = top ? 'Vista da bancada' : 'Vista da placa';
    }
    updateViewButton();
    btn.addEventListener('click', () => {
      top = !top;
      applyCamera();
      updateViewButton();
    });
    let lastSize = '';
    new ResizeObserver(() => {
      const size = mv.clientWidth + 'x' + mv.clientHeight;
      if (size !== lastSize && mv.clientWidth) { lastSize = size; if (!dirty) applyCamera(); }
    }).observe(mv);
    mv.addEventListener('camera-change', e => {
      if (e.detail.source === 'user-interaction') dirty = true;
    });

    // ---------- 右上角：操作说明、全屏 ----------
    tools();
    function tools() {
      const helpBtn = $('lab-help-btn'), help = $('lab-help');
      // 本地直接打开 HTML 时只有海报图，用不上
      if (fileMode) { helpBtn.parentElement.hidden = true; return; }

      // 操作说明：点问号开关，点别处或 Esc 关掉
      function showHelp(on) {
        help.hidden = !on;
        helpBtn.setAttribute('aria-expanded', String(on));
      }
      helpBtn.addEventListener('click', () => showHelp(help.hidden));
      document.addEventListener('pointerdown', e => {
        if (!help.hidden && !help.contains(e.target) && !helpBtn.contains(e.target)) showHelp(false);
      });
      document.addEventListener('keydown', e => { if (e.key === 'Escape' && !help.hidden) showHelp(false); });

      // 全屏：整个右侧面板（模型连同下方设置）
      const full = $('lab-full');
      if (document.fullscreenEnabled) {
        full.hidden = false;
        full.addEventListener('click', () => {
          if (document.fullscreenElement) document.exitFullscreen();
          else stage.requestFullscreen().catch(() => {});
        });
        document.addEventListener('fullscreenchange', () => {
          const on = document.fullscreenElement === stage;
          const label = on ? 'Sair da tela cheia' : 'Tela cheia';
          full.setAttribute('aria-pressed', String(on));
          full.title = label;
          full.setAttribute('aria-label', label);
        });
      }
    }

    // ---------- 模型 ----------
    const progress = $('lab-progress');
    mv.addEventListener('progress', e => {
      const p = e.detail.totalProgress;
      progress.firstElementChild.style.width = (p * 100).toFixed(1) + '%';
      progress.classList.toggle('is-done', p >= 1);
    });
    mv.addEventListener('load', () => progress.classList.add('is-done'));
    let scene = null;
    function setScene(id) {
      if (!LAB.scenes[id] || id === scene) return;
      scene = id;
      const name = LAB.models + LAB.scenes[id];
      mv.setAttribute('poster', asset(name + '.webp'));
      if (!fileMode) mv.setAttribute('src', asset(name + '.gltf'));
    }

    // ---------- 题号、分项与设置 ----------
    const steps = new Map((LAB.steps || []).map(s => [s.id, s]));
    const info = $('lab-info');
    let step = null, variant = 0;
    function show(id, index) {
      const next = steps.get(id);
      if (!next) return;
      const v = next.variants ? Math.max(0, Math.min(index ?? 0, next.variants.length - 1)) : 0;
      if (next === step && v === variant) return;
      step = next;
      variant = v;
      setScene(step.variants ? step.variants[v].scene : step.scene);
      render();
    }
    function render() {
      info.hidden = false;
      $('lab-tag').textContent = step.tag;
      mv.alt = 'Bancada montada · item ' + step.tag;
      const chips = $('lab-variants');
      chips.hidden = !step.variants;
      chips.replaceChildren(...(step.variants || []).map((item, i) => {
        const b = document.createElement('button');
        b.type = 'button';
        b.textContent = item.label;
        b.setAttribute('aria-pressed', String(i === variant));
        b.addEventListener('click', () => show(step.id, i));
        return b;
      }));
      const note = $('lab-note');
      const text = step.variants ? step.variants[variant].note : '';
      note.hidden = !text;
      note.textContent = text || '';
      $('lab-settings').replaceChildren(...step.settings.flatMap(([label, value]) => {
        const dt = document.createElement('dt');
        const dd = document.createElement('dd');
        dt.textContent = label;
        dd.textContent = value;
        return [dt, dd];
      }));
    }

    // ---------- 滚动跟随 ----------
    const markers = [...doc.querySelectorAll(steps.size ? '[data-step]' : '[data-scene]')];
    let current;
    function readingLine() {
      return narrow.matches ? stage.getBoundingClientRect().bottom + 24 : innerHeight * 0.4;
    }
    function follow() {
      const y = readingLine();
      let found = null;
      for (const el of markers) {
        if (el.getBoundingClientRect().top > y) break;
        found = el;
      }
      if (found === current) return;  // 同一锚点内保留手动选的分项
      current = found;
      if (!steps.size) { setScene(found ? found.dataset.scene : LAB.defaultScene); return; }
      if (!found) { show(LAB.steps[0].id, 0); return; }
      const id = found.dataset.step;
      const index = found.dataset.variant != null ? Number(found.dataset.variant)
                  : step && step.id === id ? variant : 0;
      show(id, index);
    }
    return {follow};
  }
})();
