/*
 * 讲义页上的填写框：带 data-key 的 input / textarea 自动保存在本机浏览器（localStorage）。
 */
(() => {
  'use strict';
  const STORE = 'psi3032-relatorio';
  let values = {};
  try { values = JSON.parse(localStorage.getItem(STORE)) || {}; } catch (e) { values = {}; }

  function init() {
    const page = location.pathname.split('/').pop() || 'index.html';
    for (const field of document.querySelectorAll('.md-typeset [data-key]')) {
      const key = page + '#' + field.dataset.key;
      if (values[key] != null) field.value = values[key];
      field.setAttribute('autocomplete', 'off');
      field.setAttribute('spellcheck', 'false');
      field.addEventListener('input', () => {
        values[key] = field.value;
        try { localStorage.setItem(STORE, JSON.stringify(values)); } catch (e) { /* 隐私模式下不保存 */ }
      });
    }
  }
  // 浏览器里的 Times New Roman 比 Word 导出的 PDF 略宽：超出 PDF 宽度的文字横向收紧到原宽度
  function fit() {
    for (const s of document.querySelectorAll('.pdf-t')) {
      s.style.transform = '';
      const box = s.clientWidth, natural = s.scrollWidth;
      if (box > 0 && natural > box + 0.5) s.style.transform = `scaleX(${(box / natural).toFixed(4)})`;
    }
  }
  let timer = 0;
  const refit = () => { clearTimeout(timer); timer = setTimeout(fit, 120); };

  function start() {
    init();
    if (document.querySelector('.pdf-t')) {
      document.fonts.ready.then(fit);
      addEventListener('resize', refit);
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
