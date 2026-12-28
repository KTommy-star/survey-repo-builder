/* survey-repo-builder project page — theme toggle, motion pause, copy buttons,
   toolkit tabs, visual-tier picker, reveal on scroll, scroll progress, nav spy. */
(function () {
  'use strict';
  var root = document.documentElement;

  /* ---------- theme: auto -> light -> dark ---------- */
  var THEME_KEY = 'srb-theme';
  var themeBtn = document.getElementById('themeBtn');
  var THEME_LABEL = { auto: '主题：自动', light: '主题：浅色', dark: '主题：深色' };
  var THEME_ORDER = ['auto', 'light', 'dark'];
  var theme = 'auto';
  try { theme = localStorage.getItem(THEME_KEY) || 'auto'; } catch (e) { theme = 'auto'; }
  if (THEME_ORDER.indexOf(theme) < 0) theme = 'auto';

  function applyTheme(next) {
    theme = next;
    if (theme === 'auto') root.removeAttribute('data-theme');
    else root.setAttribute('data-theme', theme);
    document.querySelectorAll('picture[data-art] source').forEach(function (source) {
      source.media = theme === 'auto' ? '(prefers-color-scheme: dark)' : (theme === 'dark' ? 'all' : 'not all');
    });
    if (themeBtn) {
      themeBtn.textContent = THEME_LABEL[theme];
      themeBtn.setAttribute('aria-label', THEME_LABEL[theme] + '，点击切换');
    }
    try { localStorage.setItem(THEME_KEY, theme); } catch (e) { /* storage blocked */ }
  }
  applyTheme(theme);
  if (themeBtn) {
    themeBtn.addEventListener('click', function () {
      applyTheme(THEME_ORDER[(THEME_ORDER.indexOf(theme) + 1) % THEME_ORDER.length]);
    });
  }

  /* ---------- motion pause ---------- */
  var motionBtn = document.getElementById('motionBtn');
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function setMotion(paused) {
    root.classList.toggle('motion-paused', paused);
    if (motionBtn) {
      motionBtn.textContent = paused ? '动效：关' : '动效：开';
      motionBtn.setAttribute('aria-pressed', paused ? 'true' : 'false');
    }
  }
  setMotion(!!reduce);
  if (motionBtn) {
    motionBtn.addEventListener('click', function () {
      setMotion(!root.classList.contains('motion-paused'));
    });
  }

  /* ---------- copy buttons ---------- */
  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(text);
    }
    return new Promise(function (resolve, reject) {
      var ta = document.createElement('textarea');
      ta.value = text;
      ta.setAttribute('readonly', '');
      ta.style.position = 'fixed';
      ta.style.opacity = '0';
      document.body.appendChild(ta);
      ta.select();
      try { document.execCommand('copy'); resolve(); } catch (err) { reject(err); }
      document.body.removeChild(ta);
    });
  }
  Array.prototype.forEach.call(document.querySelectorAll('.copy[data-copy]'), function (btn) {
    var idle = btn.textContent;
    btn.addEventListener('click', function () {
      copyText(btn.getAttribute('data-copy')).then(function () {
        btn.textContent = '已复制';
      }).catch(function () {
        btn.textContent = '请手动复制';
      }).then(function () {
        setTimeout(function () { btn.textContent = idle; }, 1600);
      });
    });
  });

  /* ---------- toolkit tabs (all panels stay visible without JS) ---------- */
  var tabs = document.getElementById('toolkitTabs');
  if (tabs) {
    var tabBtns = tabs.querySelectorAll('.tab-btn');
    var panels = tabs.querySelectorAll('.tab-panel');
    function selectTab(name) {
      Array.prototype.forEach.call(tabBtns, function (b) {
        b.setAttribute('aria-pressed', b.getAttribute('data-tab') === name ? 'true' : 'false');
      });
      Array.prototype.forEach.call(panels, function (p) {
        if (p.getAttribute('data-panel') === name) p.removeAttribute('hidden');
        else p.setAttribute('hidden', '');
      });
    }
    Array.prototype.forEach.call(tabBtns, function (b) {
      b.addEventListener('click', function () { selectTab(b.getAttribute('data-tab')); });
    });
    selectTab('refs');
  }

  /* ---------- visual tier picker (V0 / V1 / V2) ---------- */
  var TIERS = {
    v0: {
      title: 'V0 · 仅证据层',
      when: '没有视觉需求、论文图本身够用，或赶投稿时。默认最低档。',
      rows: [
        ['查风格库', 'no', '不查 · 跳过选型'],
        ['写 style-brief', 'no', '不写'],
        ['产出', 'yes', 'L0 原图忠实导出 + 干净排版']
      ],
      foot: '没有视觉需求也成立：编辑层插画 0 张；论文原图仍按 L0 忠实导出。'
    },
    v1: {
      title: 'V1 · 沿用既有或指定方向',
      when: '用户给了参考图或指定画风，或项目已有视觉时。不重新选型。',
      rows: [
        ['查风格库', 'no', '不查 · 直接沿用既有方向'],
        ['写 style-brief', 'no', '不写'],
        ['产出', 'yes', '沿用既有方向的编辑层，或只接原图']
      ],
      foot: '论文原图 L0 保护与 figure-integrity 登记在所有档位都适用；编辑层 SVG 工艺与验收只在做编辑层时适用。'
    },
    v2: {
      title: 'V2 · 新选方向',
      when: '明确要选风格、换风格、做视觉识别，或现有视觉不够用且用户同意时。',
      rows: [
        ['查风格库', 'yes', '查 · 只看家族表 + 选型矩阵'],
        ['写 style-brief', 'yes', '写 · 3 个候选，1 主 + 1 对比'],
        ['产出', 'yes', '收窄到 1–3 族、3 个候选后再做编辑层']
      ],
      foot: '不逐条遍历 140 条，不把全库清单倒给用户；纸鹤工坊（C12）只是案例之一。'
    }
  };
  var tierBtns = document.querySelectorAll('.tier-btn');
  var tierPanel = document.getElementById('tierPanel');
  function selectTier(name) {
    var t = TIERS[name];
    if (!t || !tierPanel) return;
    Array.prototype.forEach.call(tierBtns, function (b) {
      b.setAttribute('aria-pressed', b.getAttribute('data-tier') === name ? 'true' : 'false');
    });
    var rows = t.rows.map(function (r) {
      return '<div class="tier-row"><small>' + r[0] + '</small><b class="' + r[1] + '">' + r[2] + '</b></div>';
    }).join('');
    tierPanel.innerHTML =
      '<p class="tier-title">' + t.title + '</p>' +
      '<p class="tier-when">' + t.when + '</p>' +
      '<div class="tier-rows">' + rows + '</div>' +
      '<p class="tier-foot">' + t.foot + '</p>';
  }
  Array.prototype.forEach.call(tierBtns, function (b) {
    b.addEventListener('click', function () { selectTier(b.getAttribute('data-tier')); });
  });

  /* ---------- reveal on scroll ---------- */
  var reveal = document.querySelectorAll('[data-reveal]');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          en.target.classList.add('in');
          io.unobserve(en.target);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });
    Array.prototype.forEach.call(reveal, function (el) { io.observe(el); });
  } else {
    Array.prototype.forEach.call(reveal, function (el) { el.classList.add('in'); });
  }

  /* ---------- scroll progress + nav spy ---------- */
  var progress = document.getElementById('progress');
  var navLinks = document.querySelectorAll('.nav a');
  var sections = [];
  Array.prototype.forEach.call(navLinks, function (a) {
    var id = a.getAttribute('href').slice(1);
    var sec = document.getElementById(id);
    if (sec) sections.push({ id: id, el: sec, link: a });
  });
  function onScroll() {
    var doc = document.documentElement;
    var max = doc.scrollHeight - window.innerHeight;
    var y = window.scrollY || doc.scrollTop || 0;
    if (progress) progress.style.width = (max > 0 ? Math.min(100, (y / max) * 100) : 0) + '%';
    var current = null;
    var mark = y + 120;
    for (var i = 0; i < sections.length; i++) {
      if (sections[i].el.offsetTop <= mark) current = sections[i].id;
    }
    for (var j = 0; j < sections.length; j++) {
      if (sections[j].id === current) sections[j].link.classList.add('active');
      else sections[j].link.classList.remove('active');
    }
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  onScroll();
})();
