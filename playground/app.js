/* 想想的名画、古典乐与亲子手作馆 v1.0 · 零广告离线 PWA 交互引擎 */
(function () {
  "use strict";

  const DATA = window.ARTS_DATA;
  if (!DATA || !Array.isArray(DATA.paintings) || !Array.isArray(DATA.music)) return;

  const PAINTINGS = DATA.paintings;
  const MUSIC = DATA.music;
  const CRAFTS = DATA.crafts || [];
  const SVG_ASSETS = DATA.svgAssets || [];
  const P_BY_ID = Object.fromEntries(PAINTINGS.map((p) => [p.id, p]));
  const M_BY_ID = Object.fromEntries(MUSIC.map((m) => [m.id, m]));

  const SHELL_CACHE = "xiangxiang-art-music-shell-v11";
  const MEDIA_CACHE = "xiangxiang-art-music-media-v2";
  const PROFILE_KEY = "xiangxiang_art_music_profile_v1";
  const IDB_NAME = "xiangxiang_art_music_photos_v1";
  const IDB_STORE = "craft_photos";

  // ---------- Local Private Profile (zero upload, full JSON backup) ----------
  function loadProfile() {
    const base = {
      version: "1.0",
      age_band: "age3",
      night_mode: false,
      theme_mode: "day",
      font_size: "md",
      sfx_enabled: true,
      favorite_paintings: {},
      favorite_music: {},
      favorite_crafts: {},
      quiz_done: [],
      craft_done: {},
    };
    try {
      const raw = localStorage.getItem(PROFILE_KEY);
      if (!raw) return base;
      const saved = JSON.parse(raw);
      return {
        ...base,
        ...saved,
        favorite_paintings: saved.favorite_paintings && typeof saved.favorite_paintings === "object" ? saved.favorite_paintings : {},
        favorite_music: saved.favorite_music && typeof saved.favorite_music === "object" ? saved.favorite_music : {},
        favorite_crafts: saved.favorite_crafts && typeof saved.favorite_crafts === "object" ? saved.favorite_crafts : {},
        craft_done: saved.craft_done && typeof saved.craft_done === "object" ? saved.craft_done : {},
        quiz_done: Array.isArray(saved.quiz_done) ? saved.quiz_done : [],
      };
    } catch (_) {
      return base;
    }
  }
  const profile = loadProfile();
  function saveProfile() {
    try { localStorage.setItem(PROFILE_KEY, JSON.stringify(profile)); } catch (_) { /* ignore */ }
  }

  // ---------- Lightweight chime ----------
  let audioCtx = null;
  function playChime(kind) {
    if (!profile.sfx_enabled) return;
    try {
      const Ctx = window.AudioContext || window.webkitAudioContext;
      if (!Ctx) return;
      if (!audioCtx) audioCtx = new Ctx();
      const t0 = audioCtx.currentTime;
      const seq =
        kind === "win"
          ? [[523.25, 0], [659.25, 0.08], [783.99, 0.16]]
          : kind === "err"
            ? [[220, 0], [196, 0.1]]
            : [[659.25, 0]];
      seq.forEach(([f, d]) => {
        const osc = audioCtx.createOscillator();
        const gain = audioCtx.createGain();
        osc.type = "triangle";
        osc.frequency.value = f;
        gain.gain.setValueAtTime(0.12, t0 + d);
        gain.gain.exponentialRampToValueAtTime(0.001, t0 + d + 0.18);
        osc.connect(gain);
        gain.connect(audioCtx.destination);
        osc.start(t0 + d);
        osc.stop(t0 + d + 0.19);
      });
    } catch (_) { /* ignore */ }
  }

  // ---------- Gentle Neural Voice + Smart Speech Engine ----------
  let voicePlayer = null;
  let cachedVoices = [];
  let speakSeq = 0;
  function refreshVoices() {
    if (!("speechSynthesis" in window)) return;
    try { cachedVoices = window.speechSynthesis.getVoices() || []; } catch (_) { cachedVoices = []; }
  }
  if ("speechSynthesis" in window) {
    refreshVoices();
    try { window.speechSynthesis.addEventListener("voiceschanged", refreshVoices); } catch (_) {}
  }
  function pickGentleVoice(lang) {
    if (!cachedVoices.length) refreshVoices();
    const pref = (lang || "zh-CN").toLowerCase().slice(0, 2);
    const pool = cachedVoices.filter((v) => (v.lang || "").toLowerCase().startsWith(pref));
    if (!pool.length) return null;
    const ranks = pref === "zh"
      ? [/xiaoxiao/i, /yunxi/i, /tingting.*enhanced|tingting.*premium/i, /ting-?ting/i, /siri/i, /google.*普通话|google.*中文/i]
      : [/jenny/i, /aria/i, /samantha.*enhanced|samantha/i, /siri/i, /google us english/i];
    for (const rx of ranks) {
      const hit = pool.find((v) => rx.test(v.name || ""));
      if (hit) return hit;
    }
    return pool.find((v) => !/compact|novelty|bad|boing|albert/i.test(v.name || "")) || pool[0];
  }
  function playVoiceClip(stem, onEnd = null) {
    stopSpeak();
    try {
      voicePlayer = new Audio(`./audio/voice/${stem}.mp3`);
      voicePlayer.volume = 0.92;
      if (onEnd) { voicePlayer.onended = onEnd; voicePlayer.onerror = onEnd; }
      voicePlayer.play().catch(() => { if (onEnd) onEnd(); });
    } catch (_) { if (onEnd) onEnd(); }
  }
  function splitChunks(text) {
    const clean = String(text || "").replace(/\s+/g, " ").trim();
    if (!clean) return [];
    const parts = clean.split(/(?<=[。！？!?；;\n])/).map((s) => s.trim()).filter(Boolean);
    const out = [];
    for (const p of parts) {
      if (p.length <= 85) out.push(p);
      else for (let i = 0; i < p.length; i += 80) out.push(p.slice(i, i + 80));
    }
    return out.length ? out : [clean];
  }
  function speakText(text, lang = "zh-CN", rate = 0.88, onEnd = null) {
    stopSpeak();
    if (!("speechSynthesis" in window)) {
      if (onEnd) onEnd();
      return;
    }
    const chunks = splitChunks(text);
    if (!chunks.length) { if (onEnd) onEnd(); return; }
    const seq = ++speakSeq;
    const chosen = pickGentleVoice(lang);
    let idx = 0;
    const next = () => {
      if (seq !== speakSeq) return;
      if (idx >= chunks.length) { if (onEnd) onEnd(); return; }
      const u = new SpeechSynthesisUtterance(chunks[idx++]);
      u.lang = lang;
      if (chosen) u.voice = chosen;
      u.rate = rate;
      u.pitch = 1.0;
      u.onend = next;
      u.onerror = next;
      window.speechSynthesis.speak(u);
    };
    next();
  }

  function stopSpeak() {
    speakSeq += 1;
    if (voicePlayer) {
      try { voicePlayer.pause(); voicePlayer.currentTime = 0; } catch (_) {}
      voicePlayer = null;
    }
    try { if ("speechSynthesis" in window) window.speechSynthesis.cancel(); } catch (_) { /* ignore */ }
  }

  // ---------- Theme / Font / Night mode ----------
  function applyTheme() {
    if (window.XXCore) {
      const sh = window.XXCore.getShared();
      profile.theme_mode = sh.theme;
      profile.font_size = sh.font;
    }
    document.body.classList.toggle("night", profile.theme_mode === "night");
    document.body.classList.toggle("sepia", profile.theme_mode === "sepia");
    document.body.classList.toggle("font-lg", profile.font_size === "lg");
    document.body.classList.toggle("font-xl", profile.font_size === "xl");
    saveProfile();
  }
  function cycleTheme() {
    const seq = ["day", "sepia", "night"];
    const idx = seq.indexOf(profile.theme_mode);
    profile.theme_mode = seq[(idx + 1) % seq.length];
    if (window.XXCore) window.XXCore.setShared({ theme: profile.theme_mode });
    applyTheme();
    const names = { day: "☀️ 无波点暖纸", sepia: "🍑 暖杏护眼", night: "🌙 柔和暗夜" };
    announce(`已切换到 ${names[profile.theme_mode]}`);
  }
  function cycleFont() {
    const seq = ["md", "lg", "xl"];
    const idx = seq.indexOf(profile.font_size);
    profile.font_size = seq[(idx + 1) % seq.length];
    if (window.XXCore) window.XXCore.setShared({ font: profile.font_size });
    applyTheme();
    const names = { md: "标准", lg: "大字", xl: "特大" };
    announce(`已切换到 ${names[profile.font_size]}字号`);
  }
  function announce(text) {
    let el = document.getElementById("ann-banner");
    if (!el) {
      el = document.createElement("div");
      el.id = "ann-banner";
      el.style.cssText = "position:fixed;top:0;left:0;right:0;z-index:5000;background:var(--accent);color:#fff;font-weight:800;font-size:0.9rem;padding:0.42rem 1rem;text-align:center;opacity:0;transition:opacity 0.3s;";
      document.body.appendChild(el);
    }
    el.textContent = text;
    el.style.opacity = "1";
    setTimeout(() => { el.style.opacity = "0"; }, 1100);
  }

  // ---------- Tab navigation ----------
  const tabBtns = Array.from(document.querySelectorAll(".tab-btn"));
  const panels = Array.from(document.querySelectorAll(".panel"));
  function activateTab(id) {
    tabBtns.forEach((b) => b.classList.toggle("active", b.dataset.tab === id));
    panels.forEach((p) => p.classList.toggle("active", p.id === `panel-${id}`));
  }
  tabBtns.forEach((b) => b.addEventListener("click", () => activateTab(b.dataset.tab)));

  // ---------- Offline pack (dual-cache: shell + persistent media) ----------
  const offlineBtn = document.getElementById("btn-offline-pack");
  let offlineBusy = false;
  if (offlineBtn) {
    offlineBtn.addEventListener("click", async () => {
      if (offlineBusy) return;
      offlineBusy = true;
      const shellUrls = [
        "./", "./index.html", "./style.css", "./xx_core.css", "./xx_core.js",
        "./data.js", "./app.js", "./manifest.json",
        "./icons/icon.svg", "./icons/icon-192.png", "./icons/icon-512.png", "./icons/apple-touch-icon.png",
      ];
      const mediaUrls = [
        ...SVG_ASSETS,
        ...PAINTINGS.map((p) => p.photo),
        ...MUSIC.map((m) => m.audio),
      ];
      try {
        if (window.XXCore) {
          await window.XXCore.downloadOfflinePack({
            shellCacheName: SHELL_CACHE,
            mediaCacheName: MEDIA_CACHE,
            shellUrls,
            mediaUrls,
            button: offlineBtn,
            onDone: (r) => announce(`✅ 离线包已就绪（${r.okCount} 件），现在可以开飞行模式玩耍`),
          });
        }
      } finally {
        offlineBusy = false;
      }
    });
  }

  // ---------- Tonight 3-min strip (8 PM .. 10 PM) ----------
  function renderTonightStrip() {
    const strip = document.getElementById("tonight-strip");
    if (!strip) return;
    const now = new Date();
    const h = now.getHours();
    if (h < 19 || h > 22) { strip.style.display = "none"; return; }
    strip.style.display = "flex";
    const pIdx = (now.getDate() + now.getMonth() * 7) % PAINTINGS.length;
    const mIdx = (now.getDate() + now.getMonth() * 7) % MUSIC.length;
    const pic = PAINTINGS[pIdx];
    const tune = MUSIC[mIdx];
    strip.innerHTML = `
      <div>
        <strong style="font-size:0.92rem;">🌙 今晚 3 分钟名画 + 古典乐奇妙夜</strong>
        <div style="font-size:0.82rem;color:var(--muted);margin-top:0.15rem;">
          看看《${pic.name}》 · 听听 ${tune.composer} 的《${tune.name}》
        </div>
      </div>
      <div style="display:flex;gap:0.5rem;">
        <button class="pill-btn" id="btn-tonight-go" type="button">✨ 与爸爸妈妈开始 3 分钟</button>
      </div>`;
    document.getElementById("btn-tonight-go").addEventListener("click", () => {
      openDetail(pic);
      playChime("ok");
    });
  }

  // ---------- Gallery tab ----------
  const agePills = Array.from(document.querySelectorAll(".age-pill"));
  let filterState = { q: "", category: "all", color: "all" };

  function renderCategoryChips() {
    const container = document.getElementById("category-chips");
    if (!container) return;
    const counts = {};
    PAINTINGS.forEach((p) => { counts[p.category] = (counts[p.category] || 0) + 1; });
    const cats = ["all", ...Object.keys(counts).sort()];
    container.innerHTML = cats
      .map((c) => `<button class="chip" data-cat="${c}" type="button">${c === "all" ? `全部 ${PAINTINGS.length}` : `${c} (${counts[c]})`}</button>`)
      .join("");
    container.querySelectorAll(".chip").forEach((chip) => {
      chip.addEventListener("click", () => {
        filterState.category = chip.dataset.cat;
        container.querySelectorAll(".chip").forEach((c) => c.classList.toggle("active", c === chip));
        renderGallery();
      });
    });
    container.querySelector(".chip[data-cat='all']")?.classList.add("active");
  }

  function renderColorChips() {
    const container = document.getElementById("color-chips");
    if (!container) return;
    const colors = new Set();
    PAINTINGS.forEach((p) => {
      (p.color_word || "").split("+").forEach((s) => colors.add(s.trim()));
    });
    const cleanup = (s) => s.replace(/\+|\s+/g, "");
    const uniqColors = Array.from(colors).slice(0, 18);
    container.innerHTML = ["all", ...uniqColors]
      .map((c) => `<button class="chip" data-color="${c}" type="button">${c === "all" ? "全部颜色" : c}</button>`)
      .join("");
    container.querySelectorAll(".chip").forEach((chip) => {
      chip.addEventListener("click", () => {
        filterState.color = chip.dataset.color;
        container.querySelectorAll(".chip").forEach((c) => c.classList.toggle("active", c === chip));
        renderGallery();
      });
    });
    container.querySelector(".chip[data-color='all']")?.classList.add("active");
  }

  function galleryFiltered() {
    let list = PAINTINGS.slice();
    if (filterState.category !== "all") {
      list = list.filter((p) => p.category === filterState.category);
    }
    if (filterState.color !== "all") {
      list = list.filter((p) => (p.color_word || "").includes(filterState.color));
    }
    if (filterState.q) {
      const q = filterState.q.toLowerCase();
      list = list.filter((p) =>
        (p.name + p.artist + p.country + p.color_word + p.fun_fact).toLowerCase().includes(q));
    }
    return list;
  }

  function renderGallery() {
    const grid = document.getElementById("gallery-grid");
    if (!grid) return;
    const list = galleryFiltered();
    const age = profile.age_band;
    grid.innerHTML = list
      .map(
        (p) => `
      <button class="entry-card" data-pid="${p.id}" type="button">
        <div class="entry-thumb-wrap">
          <img class="entry-thumb" src="${p.photo}" alt="${p.name}" loading="lazy">
          ${profile.favorite_paintings[p.id] ? '<span class="stamp-badge">⭐ 已收藏</span>' : ""}
          <span class="code-badge">${p.code}</span>
        </div>
        <div class="entry-body">
          <div class="entry-title-row">
            <div class="entry-name">${p.name}</div>
          </div>
          <div class="entry-pinyin">${p.artist} · ${p.year_label}</div>
          <div class="entry-snippet">${p[age] || p.age3}</div>
          <div class="entry-tags">
            <span class="mini-tag">${p.category}</span>
            <span class="mini-tag">${p.color_word}</span>
          </div>
        </div>
      </button>`)
      .join("");
    grid.querySelectorAll(".entry-card").forEach((card) => {
      card.addEventListener("click", () => openDetail(P_BY_ID[card.dataset.pid]));
    });
    const countEl = document.getElementById("gallery-count");
    if (countEl) countEl.textContent = `共 ${list.length} 幅 · 已收藏 ${Object.keys(profile.favorite_paintings).length} 幅`;
  }

  // ---------- Detail Modal ----------
  let detailCurrent = null;
  function openDetail(item) {
    if (!item) return;
    detailCurrent = item;
    const isMusic = !!item.composer;
    document.getElementById("modal-title").textContent = isMusic
      ? `${item.name} · ${item.composer}`
      : `${item.name} · ${item.artist}`;
    document.getElementById("modal-sub").textContent = isMusic
      ? `${item.region} · ${item.instrument} · ${item.year_label} · ⏱️${item.duration_hint}`
      : `${item.country} · ${item.category} · ${item.year_label} · 🎨${item.color_word}`;

    const age = profile.age_band;
    const otherAges = ["age3", "age4", "age5"].filter((a) => a !== age);
    const otherHtml = otherAges
      .map((a) => {
        const label = { age3: "3 岁", age4: "4 岁", age5: "5-6 岁" }[a];
        return `<details class="other-ages"><summary>👶 ${label} · ${isMusic ? "指着听" : "指着看"}</summary><div style="margin-top:0.5rem;font-size:0.84rem;">${item[a]}</div></details>`;
      })
      .join("");

    const magList = Array.isArray(item.magnifier_3) && item.magnifier_3.length
      ? `<div class="info-tile" style="margin-top:0.55rem;"><strong>🔍 放大镜 3 个细节</strong><ul style="margin:0.35rem 0 0 1.1rem;padding:0;line-height:1.6;">${item.magnifier_3.map((x) => `<li>${x}</li>`).join("")}</ul></div>`
      : "";
    const deepStory = (item.habitat || item.era_background)
      ? `<div class="info-grid" style="margin-top:0.55rem;">
          ${item.habitat ? `<div class="info-tile"><strong>🌏 创作现场</strong><br>${item.habitat}</div>` : ""}
          ${item.era_background ? `<div class="info-tile"><strong>📜 时代背景</strong><br>${item.era_background}</div>` : ""}
        </div>`
      : "";
    const extraTiles = (item.poem_or_song || item.hands_on || item.safety_tip)
      ? `<div class="info-grid" style="margin-top:0.55rem;">
          ${item.poem_or_song ? `<div class="info-tile"><strong>🎵 诗与艺术警句</strong><br>${item.poem_or_song}</div>` : ""}
          ${item.hands_on ? `<div class="info-tile"><strong>✂️ 亲子手作/动作</strong><br>${item.hands_on}</div>` : ""}
        </div>
        ${item.safety_tip ? `<div class="info-tile" style="margin-top:0.55rem;"><strong>🛡️ 观展与亲子小提醒</strong><br>${item.safety_tip}</div>` : ""}`
      : "";
    const qa = item.parent_qa && Array.isArray(item.parent_qa.options) && item.parent_qa.options.length === 3 ? item.parent_qa : null;
    const qaHtml = qa
      ? `<div class="info-tile" style="margin-top:0.65rem;border:1.5px dashed var(--accent);" id="modal-qa-box">
          <strong>❓ 亲子小问答：${qa.q}</strong>
          <div style="display:flex;flex-wrap:wrap;gap:0.45rem;margin-top:0.5rem;">
            ${qa.options.map((opt, idx) => `<button class="pill-btn modal-qa-opt" data-idx="${idx}" type="button">${["A", "B", "C"][idx]}. ${opt}</button>`).join("")}
          </div>
          <div id="modal-qa-res" style="margin-top:0.45rem;font-size:0.86rem;font-weight:700;"></div>
        </div>`
      : "";

    document.getElementById("modal-body").innerHTML = `
      <div class="modal-hero">
        <div>
          <img class="modal-photo" src="${isMusic ? (item.card_svg || "./icons/icon-512.png") : item.photo}" alt="${item.name}">
          ${isMusic ? `<audio controls preload="metadata" src="${item.audio}" style="width:100%;margin-top:0.55rem;"></audio>` : ""}
          <div class="credit-line">⭐ 来源：${item.credit}</div>
        </div>
        <div>
          <div class="age-box highlight"><strong>${age === "age3" ? "👶 3 岁" : age === "age4" ? "🤔 4 岁" : "🔬 5-6 岁"}</strong> ${item[age]}</div>
          ${otherHtml}
          <div class="info-grid">
            <div class="info-tile"><strong>✨ 哇！冷知识</strong><br>${item.fun_fact}</div>
            <div class="info-tile"><strong>🎨 亲子互动</strong><br>${item.interaction}</div>
          </div>
          <div class="info-tile" style="margin-top:0.5rem;"><strong>📚 主题分类</strong> ${item.category}${isMusic ? ` · 🎻 ${item.instrument}` : ` · 🎨 ${item.color_word}`}</div>
        </div>
      </div>
      ${deepStory}
      ${magList}
      ${extraTiles}
      ${qaHtml}
      <div style="display:flex;gap:0.5rem;flex-wrap:wrap;margin-top:0.75rem;">
        <button class="primary-btn" id="btn-toggle-fav" type="button">${profile.favorite_paintings[item.id] || profile.favorite_music[item.id] ? "💔 取消收藏" : "⭐ 收藏"}</button>
        <button class="pill-btn" id="btn-play" type="button">🔊 中文口播</button>
      </div>`;

    if (qa) {
      document.querySelectorAll(".modal-qa-opt").forEach((btn) => {
        btn.addEventListener("click", () => {
          const picked = Number(btn.dataset.idx);
          const ok = picked === qa.answer;
          const res = document.getElementById("modal-qa-res");
          if (res) {
            res.style.color = ok ? "var(--green, #15803d)" : "var(--coral, #c2410c)";
            res.textContent = ok ? `✅ ${qa.explain}` : `💡 再想想哦！正确答案是 ${["A", "B", "C"][qa.answer]}. ${qa.options[qa.answer]} —— ${qa.explain}`;
          }
          playChime(ok ? "win" : "err");
        });
      });
    }

    document.getElementById("btn-toggle-fav").addEventListener("click", () => {
      const key = isMusic ? "favorite_music" : "favorite_paintings";
      if (profile[key][item.id]) delete profile[key][item.id];
      else profile[key][item.id] = 1;
      saveProfile();
      document.getElementById("btn-toggle-fav").textContent = profile[key][item.id] ? "💔 取消收藏" : "⭐ 收藏";
      playChime("ok");
      renderGallery();
    });
    document.getElementById("btn-play").addEventListener("click", () => {
      const text = `${item.name}，${item.artist || item.composer}。${item[age]}${item.fun_fact}`;
      speakText(text);
      playChime("ok");
    });

    const modal = document.getElementById("detail-modal");
    modal.classList.add("open");
    document.body.style.overflow = "hidden";
  }

  function closeModal() {
    document.getElementById("detail-modal").classList.remove("open");
    document.body.style.overflow = "";
    stopSpeak();
  }

  // ---------- Music radio ----------
  let radioIdx = 0;
  let radioPlaying = false;
  let radioShuffle = false;
  const radioAudio = document.getElementById("radio-audio");
  function renderRadio() {
    const now = document.getElementById("radio-now-playing");
    const listEl = document.getElementById("radio-track-list");
    if (!now || !listEl) return;
    const tune = MUSIC[radioIdx];
    now.textContent = radioPlaying
      ? `▶ 正在播放：${tune.composer}《${tune.name}》`
      : `⏸ 待播：${tune.composer}《${tune.name}》`;
    listEl.innerHTML = MUSIC
      .map(
        (m, i) => `
      <div class="radio-track ${i === radioIdx ? "active" : ""}" data-idx="${i}" style="display:flex;justify-content:space-between;align-items:center;gap:0.6rem;cursor:pointer;">
        <div style="display:flex;align-items:center;gap:0.65rem;min-width:0;text-align:left;">
          ${m.card_svg ? `<img src="${m.card_svg}" alt="${m.name}" loading="lazy" style="width:68px;aspect-ratio:4/3;object-fit:contain;background:#ffffff;border-radius:10px;border:1px solid var(--border);flex-shrink:0;display:block;">` : ""}
          <div style="min-width:0;">
            <div class="radio-track-name">${m.code} · ${m.name}</div>
            <div class="radio-track-meta">${m.composer} · ${m.instrument} · ${m.duration_hint}</div>
          </div>
        </div>
        <button class="pill-btn radio-detail-btn" data-mid="${m.id}" type="button" style="flex-shrink:0;font-size:0.78rem;">📖 赏析</button>
      </div>`)
      .join("");
    listEl.querySelectorAll(".radio-track").forEach((row) => {
      const i = Number(row.dataset.idx);
      row.addEventListener("click", (ev) => {
        if (ev.target.closest(".radio-detail-btn")) return;
        radioIdx = i;
        playRadio();
      });
    });
    listEl.querySelectorAll(".radio-detail-btn").forEach((btn) => {
      btn.addEventListener("click", (ev) => {
        ev.stopPropagation();
        openDetail(M_BY_ID[btn.dataset.mid]);
      });
    });
  }
  function playRadio() {
    const tune = MUSIC[radioIdx];
    if (!tune) return;
    radioAudio.src = tune.audio;
    radioAudio.play().catch(() => {});
    radioPlaying = true;
    if (window.XXCore && MUSIC[radioIdx]) {
      const m = MUSIC[radioIdx];
      window.XXCore.setMediaSession({
        title: `${m.composer} · ${m.name}`,
        artist: "想想的古典乐电台",
        album: "名画古典乐手作馆",
        onPlay: () => playRadio(),
        onPause: () => stopRadio(),
        onPrev: () => { radioIdx = (radioIdx - 1 + MUSIC.length) % MUSIC.length; playRadio(); },
        onNext: () => { radioIdx = (radioIdx + 1) % MUSIC.length; playRadio(); },
      });
    }
    renderRadio();
  }
  function stopRadio() {
    radioAudio.pause();
    radioPlaying = false;
    renderRadio();
  }
  document.getElementById("btn-radio-play")?.addEventListener("click", () => {
    if (radioPlaying) stopRadio();
    else playRadio();
  });
  document.getElementById("btn-radio-prev")?.addEventListener("click", () => {
    radioIdx = (radioIdx - 1 + MUSIC.length) % MUSIC.length;
    if (radioPlaying) playRadio(); else renderRadio();
  });
  document.getElementById("btn-radio-next")?.addEventListener("click", () => {
    radioIdx = radioShuffle
      ? Math.floor(Math.random() * MUSIC.length)
      : (radioIdx + 1) % MUSIC.length;
    if (radioPlaying) playRadio(); else renderRadio();
  });
  document.getElementById("btn-radio-shuffle")?.addEventListener("click", () => {
    radioShuffle = !radioShuffle;
    announce(radioShuffle ? "🎗 已开启随机播放" : "🎗 已按顺序循环播放");
  });

  // K2+ Music & Dance movement prompts paired with the Classical Radio
  const DANCE_MOVES = [
    "🧣 丝巾小天鹅（三拍子）：手握一条丝巾，听见高音就举过头顶慢慢转圈，低音就轻蹲像飘落雪花。",
    "👏 节奏小指挥（四拍子）：跟着强拍「拍腿 → 拍手 → 拍肩 → 举高高」，请想想决定今天是指挥快还是慢！",
    "🐘 大象与小鸟（强弱对比）：低沉浑厚时迈大象重步，轻快清脆时踮脚尖当林间小鸟飞舞。",
    "🗿 音乐木头人（专注力游戏）：音乐响起自由摇摆，爸爸妈妈随时点暂停，一停就立刻摆出可爱雕塑姿势！",
    "🌊 小海浪手臂操（舒展放松）：双臂像画里的海浪一高一低温柔波浪，不强行压腿下腰，享受舒展乐趣。",
  ];
  let danceIdx = 0;
  function renderDanceMove() {
    const el = document.getElementById("dance-move-text");
    if (el) el.innerHTML = `<strong>🩰 中班起音乐舞蹈律动：</strong>${DANCE_MOVES[danceIdx % DANCE_MOVES.length]}`;
  }
  document.getElementById("btn-dance-next")?.addEventListener("click", () => {
    danceIdx += 1;
    renderDanceMove();
    playVoiceClip(`dance_${danceIdx % DANCE_MOVES.length}`);
  });
  renderDanceMove();

  radioAudio.addEventListener("ended", () => {
    radioIdx = radioShuffle
      ? Math.floor(Math.random() * MUSIC.length)
      : (radioIdx + 1) % MUSIC.length;
    playRadio();
  });

  // ---------- Quiz: painting name / classical track / composer ----------
  let quizState = { answer: null, score: 0, round: 0 };
  function newQuizRound() {
    const mode = document.getElementById("quiz-mode").value;
    quizState.round++;
    document.getElementById("quiz-score-line").textContent = `第 ${quizState.round} 轮 · 已答对 ${quizState.score} 题`;
    const clue = document.getElementById("quiz-clue-box");
    const optionsDiv = document.getElementById("quiz-options");
    const feedbackDiv = document.getElementById("quiz-feedback");
    feedbackDiv.textContent = "";

    if (mode === "painting") {
      const target = PAINTINGS[Math.floor(Math.random() * PAINTINGS.length)];
      quizState.answer = target;
      clue.innerHTML = `
        <div style="font-size:0.88rem;font-weight:800;margin-bottom:0.5rem;">🖼️ 仔细看这幅传世名画，猜猜它的名字吧！（提示：${target.age3}）</div>
        <img src="${target.photo}" alt="猜名画" style="max-height:240px;max-width:100%;border-radius:12px;display:block;margin:0 auto;">`;
      const others = PAINTINGS.filter((p) => p.id !== target.id).sort(() => Math.random() - 0.5).slice(0, 3);
      const options = [target, ...others].sort(() => Math.random() - 0.5);
      optionsDiv.innerHTML = options.map((p) => `
        <button class="game-opt" data-pid="${p.id}" type="button">
          <div style="font-size:1.3rem;">🎨</div>
          <div style="font-size:0.88rem;font-weight:800;text-align:center;">${p.name}</div>
          <div style="font-size:0.74rem;color:var(--muted);text-align:center;">${p.artist}</div>
        </button>`).join("");
      optionsDiv.querySelectorAll(".game-opt").forEach((btn) => {
        btn.addEventListener("click", () => {
          const isCorrect = btn.dataset.pid === target.id;
          btn.classList.add(isCorrect ? "correct" : "wrong");
          feedbackDiv.textContent = isCorrect
            ? `✅ 对啦！这就是 ${target.artist} 的《${target.name}》！`
            : `💡 再看看哦，这幅画是 ${target.artist} 的《${target.name}》！`;
          playChime(isCorrect ? "win" : "err");
          playVoiceClip(isCorrect ? "praise" : "try_again");
          if (isCorrect) quizState.score++;
        });
      });
    } else if (mode === "track") {
      const tune = MUSIC[Math.floor(Math.random() * MUSIC.length)];
      quizState.answer = tune;
      clue.innerHTML = `
        <div style="font-size:0.88rem;font-weight:800;margin-bottom:0.4rem;">🐾 闭眼静静听这段 15 秒古典乐，猜猜它是哪首名曲？（提示：${tune.age3}）</div>
        <button class="primary-btn" id="btn-quiz-play" type="button">▶ 播放这段 15 秒音乐</button>`;
      document.getElementById("btn-quiz-play").addEventListener("click", () => {
        radioAudio.src = tune.audio;
        radioAudio.play().catch(() => {});
      });
      const others = MUSIC.filter((m) => m.id !== tune.id).sort(() => Math.random() - 0.5).slice(0, 3);
      const options = [tune, ...others].sort(() => Math.random() - 0.5);
      optionsDiv.innerHTML = options.map((m) => `
        <button class="game-opt" data-mid="${m.id}" type="button">
          <div style="font-size:1.3rem;">🎵</div>
          <div style="font-size:0.86rem;font-weight:800;text-align:center;">${m.name}</div>
          <div style="font-size:0.74rem;color:var(--muted);text-align:center;">${m.composer}</div>
        </button>`).join("");
      optionsDiv.querySelectorAll(".game-opt").forEach((btn) => {
        btn.addEventListener("click", () => {
          const isCorrect = btn.dataset.mid === tune.id;
          btn.classList.add(isCorrect ? "correct" : "wrong");
          feedbackDiv.textContent = isCorrect
            ? `✅ 太棒了！这段音乐正是《${tune.name}》！`
            : `💡 这段音乐是 ${tune.composer} 的《${tune.name}》哦！`;
          playChime(isCorrect ? "win" : "err");
          playVoiceClip(isCorrect ? "praise" : "try_again");
          if (isCorrect) quizState.score++;
        });
      });
    } else {
      const tune = MUSIC[Math.floor(Math.random() * MUSIC.length)];
      quizState.answer = tune;
      clue.innerHTML = `
        <div style="font-size:0.88rem;font-weight:800;margin-bottom:0.4rem;">🎼 听听这段 15 秒旋律，猜猜是哪位作曲家写的？</div>
        <button class="primary-btn" id="btn-quiz-play" type="button">▶ 播放这段 15 秒音乐</button>`;
      document.getElementById("btn-quiz-play").addEventListener("click", () => {
        radioAudio.src = tune.audio;
        radioAudio.play().catch(() => {});
      });
      const others = MUSIC.filter((m) => m.composer !== tune.composer).sort(() => Math.random() - 0.5);
      const distinct = [];
      const seen = new Set([tune.composer]);
      for (const m of others) {
        if (!seen.has(m.composer) && distinct.length < 3) {
          distinct.push(m);
          seen.add(m.composer);
        }
      }
      const options = [tune, ...distinct].sort(() => Math.random() - 0.5);
      optionsDiv.innerHTML = options.map((m) => `
        <button class="game-opt" data-mid="${m.id}" type="button">
          <div style="font-size:1.5rem;line-height:1;">🎼</div>
          <div style="font-size:0.86rem;font-weight:800;text-align:center;">${m.composer}</div>
          <div style="font-size:0.72rem;color:var(--muted);text-align:center;">${m.region}</div>
        </button>`).join("");
      optionsDiv.querySelectorAll(".game-opt").forEach((btn) => {
        btn.addEventListener("click", () => {
          const sel = M_BY_ID[btn.dataset.mid];
          const isCorrect = sel && sel.composer === tune.composer;
          btn.classList.add(isCorrect ? "correct" : "wrong");
          feedbackDiv.textContent = isCorrect
            ? `✅ 太棒了！这首《${tune.name}》确实是 ${tune.composer} 写的！`
            : `💡 这首《${tune.name}》的作曲家是 ${tune.composer} 哦！`;
          playChime(isCorrect ? "win" : "err");
          playVoiceClip(isCorrect ? "praise" : "try_again");
          if (isCorrect) quizState.score++;
        });
      });
    }
  }
  document.getElementById("btn-quiz-next")?.addEventListener("click", newQuizRound);
  document.getElementById("quiz-mode")?.addEventListener("change", newQuizRound);

  // ---------- Instrument quiz ----------
  let insState = { answer: null };
  const INSTRUMENT_ICONS = {
    "大提琴独奏": "🎻 大提琴",
    "低音提琴+大提琴独奏": "🎻 大提琴家族",
    "钢琴": "🎹 钢琴",
    "钢琴 + 大提琴": "🎹 钢琴与大提琴",
    "钢琴伴奏 ": "🎹 钢琴伴奏",
    "小提琴协奏快板": "🎻 小提琴",
    "小提琴快弓": "🎻 小提琴",
    "长笛独奏": "🪈 长笛",
    "长笛与双簧管对唱": "🪈 木管乐器",
    "小号独奏": "🎺 小号",
    "小号协奏快板": "🎺 小号",
    "竖琴独奏引子": "🪕 竖琴",
    "竖琴与交响乐队": "🪕 竖琴与乐队",
    "管风琴与全体乐队": "🎹 管风琴",
    "全体小提琴只拨不用弓": "🎻 弦乐拨弦",
    "全体小提琴": "🎻 全体提琴",
    "低音提琴": "🎻 低音提琴",
    "木管与华丽交响乐": "🎼 木管与乐队",
    "管弦乐全奏": "🎼 管弦乐全奏",
    "弦乐华尔兹": "🎻 弦乐",
    "弦乐轻轻 + 全体大奏": "🎻 弦乐与定音鼓",
    "低音提琴+大提琴独加": "🎻 大提琴家族",
    "鲁特琴 + 长笛": "🪕 双乐器",
    "钢片琴 Celesta": "🪕 钢片琴",
    "木琴": "🪕 木琴",
    "大提琴独奏 ": "🎻 大提琴",
    "小号独奏 ": "🎺 小号",
  };
  function newInstrumentRound() {
    const tune = MUSIC[Math.floor(Math.random() * MUSIC.length)];
    insState.answer = tune;
    document.getElementById("ins-score-line").textContent = "齐心协力，闭上眼睛，听一听是什么乐器在唱歌？";
    const clue = document.getElementById("ins-clue");
    clue.innerHTML = `
      <div style="font-size:0.88rem;font-weight:800;margin-bottom:0.4rem;">👂 闭上眼睛，爸爸妈妈点播放，告诉我们这像什么乐器在唱歌？</div>
      <button class="primary-btn" id="btn-ins-play" type="button">▶ 播放这段 15 秒音乐</button>`;
    document.getElementById("btn-ins-play").addEventListener("click", () => {
      radioAudio.src = tune.audio;
      radioAudio.play().catch(() => {});
    });

    const optionsDiv = document.getElementById("ins-options");
    const feedbackDiv = document.getElementById("ins-feedback");
    feedbackDiv.textContent = "";

    function instrumentLabel(raw) {
      const s = (raw || "").trim();
      if (INSTRUMENT_ICONS[s]) return INSTRUMENT_ICONS[s];
      if (s.includes("二胡")) return "🎻 二胡";
      if (s.includes("长笛")) return "🪈 长笛";
      if (s.includes("小号")) return "🎺 小号";
      if (s.includes("竖琴")) return "🪕 竖琴";
      if (s.includes("管风琴")) return "🎹 管风琴";
      if (s.includes("木琴")) return "🪘 木琴";
      if (s.includes("钢片琴")) return "🔔 钢片琴";
      if (s.includes("大提琴") || s.includes("低音提琴")) return "🎻 大提琴";
      if (s.includes("小提琴") || s.includes("弦乐")) return "🎻 小提琴与弦乐";
      if (s.includes("钢琴")) return "🎹 钢琴";
      return `🎼 ${s || "管弦乐"}`;
    }
    const targetLabel = instrumentLabel(tune.instrument);
    const others = MUSIC.filter((m) => instrumentLabel(m.instrument) !== targetLabel).sort(() => Math.random() - 0.5);
    const distinct = [];
    const seen = new Set([targetLabel]);
    for (const m of others) {
      const lbl = instrumentLabel(m.instrument);
      if (!seen.has(lbl) && distinct.length < 3) {
        distinct.push(m);
        seen.add(lbl);
      }
    }
    const options = [tune].concat(distinct).sort(() => Math.random() - 0.5);
    optionsDiv.innerHTML = options.map((m) => {
      const icon = instrumentLabel(m.instrument);
      const parts = icon.split(" ");
      return `<button class="game-opt" data-mid="${m.id}" type="button">
        <div style="font-size:1.8rem;line-height:1;">${parts[0]}</div>
        <div style="font-size:0.86rem;font-weight:800;text-align:center;">${parts.slice(1).join(" ")}</div>
        <div style="font-size:0.72rem;color:var(--muted);text-align:center;">${m.composer}</div>
      </button>`;
    }).join("");
    optionsDiv.querySelectorAll(".game-opt").forEach((btn) => {
      btn.addEventListener("click", () => {
        const sel = M_BY_ID[btn.dataset.mid];
        const isCorrect = sel && instrumentLabel(sel.instrument) === targetLabel;
        btn.classList.add(isCorrect ? "correct" : "wrong");
        feedbackDiv.textContent = isCorrect
          ? `✅ 太棒了！这首小曲确实是 ${targetLabel} 在唱歌！`
          : `💡 这段曲子是 ${targetLabel}（${tune.instrument}）在唱歌哦！`;
        playChime(isCorrect ? "win" : "err");
      });
    });
  }
  document.getElementById("btn-ins-next")?.addEventListener("click", newInstrumentRound);

  // ---------- Color mixer ----------
  const COLORS = [
    { name: "红", hex: "#DC2626", code: "red" },
    { name: "黄", hex: "#FBBF24", code: "yellow" },
    { name: "蓝", hex: "#2563EB", code: "blue" },
    { name: "白", hex: "#F8FAFC", code: "white" },
    { name: "黑", hex: "#1F2937", code: "black" },
  ];
  const MIX_RESULT = {
    "red+yellow": { hex: "#EA580C", label: "橙（像太阳的余晖）" },
    "yellow+red": { hex: "#EA580C", label: "橙（像橙子汽水）" },
    "red+blue": { hex: "#7C4DBA", label: "紫（像薰衣草）" },
    "blue+red": { hex: "#7C4DBA", label: "紫（像紫罗兰）" },
    "yellow+blue": { hex: "#16A34A", label: "绿（像春天的树叶）" },
    "blue+yellow": { hex: "#16A34A", label: "绿（像青蛙）" },
    "red+white": { hex: "#FDA4AF", label: "粉（像棉花糖）" },
    "white+red": { hex: "#FDA4AF", label: "粉（像小裙子）" },
    "blue+white": { hex: "#93C5FD", label: "淡蓝（像晴天）" },
    "white+blue": { hex: "#93C5FD", label: "淡蓝（像天空）" },
    "red+black": { hex: "#1F2937", label: "深红（像夜晚玫瑰）" },
    "black+red": { hex: "#1F2937", label: "深红（像夜空）" },
    "yellow+white": { hex: "#FDE68A", label: "米黄（像牛奶）" },
    "white+yellow": { hex: "#FDE68A", label: "米黄（像奶油）" },
  };
  let mixerState = { a: null, b: null };
  function renderMixer() {
    const aEl = document.getElementById("mixer-a");
    const bEl = document.getElementById("mixer-b");
    const resultEl = document.getElementById("mixer-result");
    const answerEl = document.getElementById("mixer-answer");
    const storyEl = document.getElementById("mixer-story");
    if (!aEl || !bEl || !resultEl || !answerEl || !storyEl) return;
    aEl.innerHTML = COLORS.map((c) => `
      <button class="color-btn" data-code="${c.code}" data-slot="a" type="button" style="background:${c.hex};" title="${c.name}"></button>`).join("");
    bEl.innerHTML = COLORS.map((c) => `
      <button class="color-btn" data-code="${c.code}" data-slot="b" type="button" style="background:${c.hex};" title="${c.name}"></button>`).join("");

    function update() {
      if (mixerState.a && mixerState.b) {
        const r = MIX_RESULT[`${mixerState.a}+${mixerState.b}`];
        if (r) {
          resultEl.style.background = r.hex;
          resultEl.textContent = "🎨";
          answerEl.textContent = `${COLORS.find((c) => c.code === mixerState.a)?.name} + ${COLORS.find((c) => c.code === mixerState.b)?.name} = ${r.label}`;
          storyEl.textContent = "孩子发现了：原来颜色可以像积木一样叠加出新世界！";
          playChime("win");
        } else {
          answerEl.textContent = "这两个颜色还没试过，再换一种组合！";
        }
      } else {
        resultEl.style.background = "var(--surface)";
        resultEl.textContent = "? ？";
        answerEl.textContent = "";
        storyEl.textContent = "";
      }
    }
    aEl.querySelectorAll(".color-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        aEl.querySelectorAll(".color-btn").forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        mixerState.a = btn.dataset.code;
        playChime("ok");
        update();
      });
    });
    bEl.querySelectorAll(".color-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        bEl.querySelectorAll(".color-btn").forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        mixerState.b = btn.dataset.code;
        playChime("ok");
        update();
      });
    });
    document.getElementById("btn-mixer-reset").addEventListener("click", () => {
      mixerState = { a: null, b: null };
      aEl.querySelectorAll(".color-btn").forEach((b) => b.classList.remove("active"));
      bEl.querySelectorAll(".color-btn").forEach((b) => b.classList.remove("active"));
      update();
    });
    update();
  }

  // ---------- Crafts (placeholder if crafts list empty) ----------
  const CRAFT_DEFAULT = [
    { id: "spring-peach", season: "spring", title: "🌸 春天·桃花印指画", material: "水粉 + 手指", age: "3+" },
    { id: "spring-willow", season: "spring", title: "🌿 春天·撕纸柳树", material: "彩纸 + 双面胶", age: "4+" },
    { id: "spring-dandelion", season: "spring", title: "🌼 春天·蒲公英水彩", material: "水粉 + 圆海绵", age: "3+" },
    { id: "summer-sea", season: "summer", title: "🌊 夏天·大海盐画", material: "水粉 + 盐", age: "4+" },
    { id: "summer-sunflower", season: "summer", title: "🌻 夏天·向日葵拼贴", material: "彩纸 + 双面胶", age: "3+" },
    { id: "summer-thunder", season: "summer", title: "⛈️ 夏天·雷声纸碗", material: "碗 + 黄豆", age: "3+" },
    { id: "autumn-leaf", season: "autumn", title: "🍂 秋天·枫叶描红", material: "蜡笔 + 白纸", age: "4+" },
    { id: "autumn-pumpkin", season: "autumn", title: "🎃 秋天·南瓜灯纸艺", material: "橙色纸 + 搅棍", age: "5+" },
    { id: "autumn-wheat", season: "autumn", title: "🌾 秋天·麦穗拓印", material: "擀面杖 + 颜料", age: "3+" },
    { id: "winter-snow", season: "winter", title: "❄️ 冬天·雪花撕纸", material: "白纸 + 折叠", age: "4+" },
    { id: "winter-ice", season: "winter", title: "❄️ 冬天·冰晶晕染", material: "水彩 + 盐", age: "5+" },
    { id: "winter-lantern", season: "winter", title: "🏮 冬天·新年灯笼", material: "红纸 + 搅棍", age: "4+" },
  ];
  const FULL_CRAFT = (CRAFTS.length > 0 ? CRAFTS : CRAFT_DEFAULT);
  let craftSeason = "all";
  document.querySelectorAll("[data-craft-season]").forEach((btn) => {
    btn.addEventListener("click", () => {
      craftSeason = btn.dataset.craftSeason;
      document.querySelectorAll("[data-craft-season]").forEach((b) => b.classList.toggle("active", b === btn));
      renderCrafts();
    });
  });
  function openCraftDetail(c) {
    if (!c) return;
    const seasonLabel = c.season === "spring" ? "🌸 春季" : c.season === "summer" ? "☀️ 夏季" : c.season === "autumn" ? "🍂 秋季" : "❄️ 冬季";
    document.getElementById("modal-title").textContent = c.title;
    document.getElementById("modal-sub").textContent = `${seasonLabel}亲子手作 · 👶 ${c.age} · ⏱️ ${c.duration || "15–20 分钟"}`;
    const mats = Array.isArray(c.materials) && c.materials.length ? c.materials : [c.material || "画纸与彩笔"];
    const steps = Array.isArray(c.steps) && c.steps.length ? c.steps : [c.tip || "自由创作！"];
    document.getElementById("modal-body").innerHTML = `
      <div class="modal-hero">
        <div>
          ${c.card_svg ? `<img class="modal-photo" src="${c.card_svg}" alt="${c.title}" style="object-fit:contain;background:var(--surface-soft);">` : ""}
        </div>
        <div>
          <div class="age-box highlight"><strong>🧰 准备材料（家中随手可得）</strong><br>${mats.join(" · ")}</div>
          <div class="info-tile" style="margin-top:0.55rem;">
            <strong>✂️ 分步做法（约 ${c.duration || "15 分钟"}）</strong>
            <ol style="margin:0.35rem 0 0 1.2rem;padding:0;line-height:1.7;">${steps.map((s) => `<li>${s}</li>`).join("")}</ol>
          </div>
        </div>
      </div>
      <div class="info-grid" style="margin-top:0.55rem;">
        <div class="info-tile"><strong>💬 陪玩夸奖金句</strong><br>${c.parent_talk || "「你选的颜色和想法真有创意！」"}</div>
        <div class="info-tile"><strong>🛡️ 安全小提醒</strong><br>${c.safety || "选用可水洗儿童安全材料，剪裁环节由大人协助。"}</div>
      </div>
      <div style="display:flex;gap:0.5rem;flex-wrap:wrap;margin-top:0.75rem;">
        <button class="primary-btn" id="btn-craft-done" type="button">${profile.craft_done[c.id] ? "✅ 已完成这件作品" : "🎨 打卡：和想想一起做完啦！"}</button>
        <button class="pill-btn" id="btn-craft-speak" type="button">🔊 朗读步骤</button>
      </div>`;
    document.getElementById("btn-craft-done").addEventListener("click", () => {
      if (profile.craft_done[c.id]) delete profile.craft_done[c.id];
      else profile.craft_done[c.id] = 1;
      saveProfile();
      playChime(profile.craft_done[c.id] ? "win" : "ok");
      document.getElementById("btn-craft-done").textContent = profile.craft_done[c.id] ? "✅ 已完成这件作品" : "🎨 打卡：和想想一起做完啦！";
      renderCrafts();
    });
    document.getElementById("btn-craft-speak").addEventListener("click", () => {
      speakText(`${c.title}。准备材料：${mats.join("、")}。做法：${steps.join(" ")}`);
      playChime("ok");
    });
    const modal = document.getElementById("detail-modal");
    modal.classList.add("open");
    document.body.style.overflow = "hidden";
  }

  function renderCrafts() {
    const grid = document.getElementById("craft-grid");
    if (!grid) return;
    const shown = craftSeason === "all" ? FULL_CRAFT : FULL_CRAFT.filter((c) => c.season === craftSeason);
    grid.innerHTML = shown
      .map(
        (c) => `
      <button class="entry-card" data-cid="${c.id}" type="button" style="text-align:left;">
        ${c.card_svg ? `<div style="aspect-ratio:4/3;overflow:hidden;background:#ffffff;"><img src="${c.card_svg}" alt="${c.title}" loading="lazy" style="width:100%;height:100%;object-fit:contain;background:#ffffff;display:block;"></div>` : ""}
        <div class="entry-body" style="padding:0.85rem 1rem;">
          <div class="entry-title-row">
            <div class="entry-name">${c.title}</div>
          </div>
          <div class="entry-pinyin">👶 ${c.age} · ⏱️ ${c.duration || "15 分钟"} · ${c.material}</div>
          ${c.tip ? `<div class="entry-snippet">${c.tip}</div>` : ""}
          <div class="entry-tags">
            <span class="mini-tag">${c.season === "spring" ? "🌸 春" : c.season === "summer" ? "☀️ 夏" : c.season === "autumn" ? "🍂 秋" : "❄️ 冬"}</span>
            <span class="mini-tag">📖 点我看 4 步详案</span>
            ${profile.craft_done[c.id] ? '<span class="mini-tag" style="background:var(--amber-soft);color:var(--amber);">✓ 已完成</span>' : ""}
          </div>
        </div>
      </button>`)
      .join("");
    const countEl = document.getElementById("craft-count");
    if (countEl) countEl.textContent = `当前 ${shown.length} / 共 ${FULL_CRAFT.length} 张手作卡 · 已完成 ${Object.keys(profile.craft_done).length} 张`;
    grid.querySelectorAll(".entry-card").forEach((card) => {
      card.addEventListener("click", () => {
        const c = FULL_CRAFT.find((x) => x.id === card.dataset.cid);
        if (c) openCraftDetail(c);
      });
    });
  }

  // ---------- Print Center ----------
  function renderPrint() {
    const select = document.getElementById("print-theme-select");
    if (select) {
      select.innerHTML = `
        <option value="famous-painters">6 位大画家精选</option>
        <option value="chinese-masters">4 位中国水墨大师精选</option>
        <option value="vangogh-monet">梵高 + 莫奈双人精选</option>
        <option value="animals">动物与自然主题精选</option>`;
    }
    document.getElementById("btn-do-print").addEventListener("click", () => {
      const mode = document.querySelector(".pill-btn.active[data-print-mode]")?.dataset.printMode || "bingo";
      renderPrintSheet(mode);
      setTimeout(() => window.print(), 350);
    });
    document.getElementById("print-theme-select")?.addEventListener("change", () => {
      renderPrintSheet(document.querySelector(".pill-btn.active[data-print-mode]")?.dataset.printMode || "bingo");
    });
    document.querySelectorAll("[data-print-mode]").forEach((btn) => {
      btn.addEventListener("click", () => {
        document.querySelectorAll("[data-print-mode]").forEach((b) => b.classList.toggle("active", b === btn));
        renderPrintSheet(btn.dataset.printMode);
      });
    });
    renderPrintSheet("calendar"); // default
  }
  function renderPrintSheet(mode) {
    const wrap = document.getElementById("print-preview");
    if (!wrap) return;
    let html = '<div class="print-sheet">';
    if (mode === "calendar") {
      const seasons = [["🌸 春", "spring"], ["☀️ 夏", "summer"], ["🍂 秋", "autumn"], ["❄️ 冬", "winter"]];
      html += `<div class="print-title">本年的 12 张家庭手作月历</div>`;
      html += `<div class="print-sub">在喜欢的季度月历卡上画上✓ 或贴上小贴纸，完成后回头看一看一年的作品收纳！</div>`;
      html += `<div class="bingo-grid" style="grid-template-columns:repeat(2,1fr);gap:0.9rem;">`;
      seasons.forEach(([label, season]) => {
        const items = FULL_CRAFT.filter((c) => c.season === season).slice(0, 5);
        html += `<div class="bingo-cell" style="background:var(--card);border-color:var(--accent);"><strong>${label}季手作月历</strong>${items.map((c) => `<span>${c.title}</span>`).join("")}</div>`;
      });
      html += `</div>`;
    } else if (mode === "bingo") {
      const paintings = [
        PAINTINGS.find((p) => p.id === "starry-night"),
        PAINTINGS.find((p) => p.id === "sunflowers"),
        PAINTINGS.find((p) => p.id === "water-lilies"),
        PAINTINGS.find((p) => p.id === "mona-lisa"),
        PAINTINGS.find((p) => p.id === "great-wave"),
        PAINTINGS.find((p) => p.id === "composition-mondrian"),
        PAINTINGS.find((p) => p.id === "qianli-jiangshan"),
        PAINTINGS.find((p) => p.id === "autumn-children"),
        PAINTINGS.find((p) => p.id === "playful-cat"),
      ].filter(Boolean);
      html += `<div class="print-title">3×3 名画 Bingo 挑战卡</div>`;
      html += `<div class="print-sub">与爸爸妈妈和孩子比赛：先找出所有画名、找出最喜欢的 3 幅名画贴小贴纸！</div>`;
      html += `<div class="bingo-grid">`;
      paintings.slice(0, 9).forEach((p) => {
        html += `<div class="bingo-cell"><img src="${p.photo}" alt="${p.name}"><strong>${p.name}</strong><span>${p.artist}</span></div>`;
      });
      html += `</div>`;
    } else {
      // flash
      const painters = [
        { name: "梵高", icon: "🌻", title: "《星月夜》与《向日葵》", hex: "#FBBF24" },
        { name: "莫奈", icon: "💦", title: "《睡莲》与《撑伞的女人》", hex: "#3B82F6" },
        { name: "苏汉臣", icon: "🧸", title: "《秋庭戏婴图》", hex: "#EA580C" },
        { name: "宋徽宗", icon: "🕊️", title: "《瑞鹤图》", hex: "#0284C7" },
        { name: "马蒂斯", icon: "⛵", title: "《粉色桃花》", hex: "#EC4899" },
        { name: "蒙德里安", icon: "🟥", title: "《红黄蓝》", hex: "#DC2626" },
        { name: "雷诺阿", icon: "👒", title: "《两个姐妹（在露台上）》", hex: "#F59E0B" },
        { name: "葛饰北斋", icon: "🌊", title: "《神奈川》", hex: "#0EA5E9" },
        { name: "德加", icon: "🎀", title: "《蓝色舞者》", hex: "#A78BFA" },
      ];
      html += `<div class="print-title">9 位世界大画家迷你闪卡</div>`;
      html += `<div class="print-sub">爸爸妈妈和想想剪下这 9 张闪卡，装进小盒子玩「摸一张说一幅名画」游戏！</div>`;
      html += `<div class="flash-grid">`;
      painters.forEach((p) => {
        html += `<div class="flash-card"><div style="background:${p.hex};color:#fff;padding:0.45rem;border-radius:8px;font-weight:800;text-align:center;margin-bottom:0.4rem;font-size:0.85rem;">${p.icon} ${p.name}</div><div style="text-align:center;font-size:0.76rem;color:var(--muted);padding-bottom:0.2rem;">${p.title}</div></div>`;
      });
      html += `</div>`;
    }
    html += `<div class="print-footer">想想的名画古典乐手作馆 · A4 打印 · 一件一件收集更多温柔</div>`;
    html += `</div>`;
    wrap.innerHTML = html;
  }

  // ---------- Eye rest reminder (every 15 min active) ----------
  let eyeTimer = null;
  function startEyeReminder() {
    if (eyeTimer) clearInterval(eyeTimer);
    eyeTimer = setInterval(() => {
      let el = document.querySelector(".xx-eye-banner");
      if (!el) {
        el = document.createElement("div");
        el.className = "xx-eye-banner";
        document.body.appendChild(el);
      }
      el.innerHTML = `
        <div>🎨 已经一起看画 / 听曲 15 分钟啦，现在陪想想走两步远眺 20 秒、喝一杯温水！</div>
        <button class="pill-btn" type="button" id="btn-eye-ok">好嘞，去玩一会</button>`;
      document.getElementById("btn-eye-ok").addEventListener("click", () => {
        el.remove();
      });
      el.style.display = "flex";
      setTimeout(() => { el.style.display = "none"; }, 60_000);
    }, 15 * 60 * 1000);
  }

  // ---------- Wiring ----------
  document.getElementById("btn-night")?.addEventListener("click", cycleTheme);
  document.getElementById("btn-font-size")?.addEventListener("click", cycleFont);
  document.getElementById("btn-sfx")?.addEventListener("click", () => {
    profile.sfx_enabled = !profile.sfx_enabled;
    saveProfile();
    announce(profile.sfx_enabled ? "🔔 音效已开启" : "🔕 音效已关闭");
  });
  document.getElementById("btn-random")?.addEventListener("click", () => {
    const pick = PAINTINGS[Math.floor(Math.random() * PAINTINGS.length)];
    openDetail(pick);
  });
  document.getElementById("btn-reset-filter")?.addEventListener("click", () => {
    filterState = { q: "", category: "all", color: "all" };
    document.getElementById("search-input").value = "";
    renderCategoryChips();
    renderColorChips();
    renderGallery();
  });
  document.getElementById("search-input")?.addEventListener("input", (e) => {
    filterState.q = e.target.value;
    renderGallery();
  });
  agePills.forEach((btn) => {
    btn.addEventListener("click", () => {
      profile.age_band = btn.dataset.age;
      saveProfile();
      agePills.forEach((b) => b.classList.toggle("active", b === btn));
      renderGallery();
    });
  });
  document.getElementById("btn-close-modal")?.addEventListener("click", closeModal);
  document.getElementById("detail-modal")?.addEventListener("click", (e) => {
    if (e.target.id === "detail-modal") closeModal();
  });
  document.getElementById("btn-stop-speak")?.addEventListener("click", stopSpeak);

  // ---------- Boot ----------
  applyTheme();
  renderCategoryChips();
  renderColorChips();
  renderGallery();
  renderTonightStrip();
  renderRadio();
  renderMixer();
  renderCrafts();
  renderPrint();
  if (window.XXCore) {
    window.XXCore.startEyeTimer({
      pillContainer: document.querySelector(".topbar-actions"),
      tip: "抱想想看看窗外远处 20 秒，或闭眼只听古典乐电台休息一会儿。",
    });
    window.XXCore.initKidMode({ container: document.querySelector(".topbar-actions") });
    window.XXCore.initMinimalChrome({ slug: "art-music", primaryTabs: ["gallery", "radio", "mixer", "quiz"] });
    const dl = window.XXCore.parseDeepLink();
    if (dl.tab && document.querySelector(`.tab-btn[data-tab="${dl.tab}"]`)) {
      activateTab(dl.tab);
    }
    if (dl.id) {
      const pic = PAINTINGS.find((p) => p.id === dl.id);
      if (pic) openDetail(pic);
    }
  } else {
    startEyeReminder();
  }

  // Service Worker registration
  if ("serviceWorker" in navigator && location.protocol.startsWith("http")) {
    navigator.serviceWorker.register("./sw.js").catch(() => {});
  }
})();
