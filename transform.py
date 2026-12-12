# -*- coding: utf-8 -*-
"""把 MusicSquare 改造成 Avril 的音乐站：浅色少女风 + 文案替换。核心逻辑不动。"""
import urllib.parse

P = 'index.html'
s = open(P, encoding='utf-8').read()
orig_len = len(s)

# ---------- 1. 头像：内联 SVG（浅粉渐变 + 字母 A），完全自包含 ----------
svg = (
    "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'>"
    "<defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'>"
    "<stop offset='0' stop-color='#ffd6e8'/>"
    "<stop offset='1' stop-color='#e2d4ff'/>"
    "</linearGradient></defs>"
    "<circle cx='50' cy='50' r='50' fill='url(#g)'/>"
    "<circle cx='50' cy='50' r='43' fill='none' stroke='#ffffff' stroke-opacity='0.65' stroke-width='2'/>"
    "<text x='50' y='69' font-size='58' font-family='Georgia,serif' font-style='italic' "
    "font-weight='bold' text-anchor='middle' fill='#ffffff'>A</text>"
    "</svg>"
)
avatar_uri = 'data:image/svg+xml,' + urllib.parse.quote(svg, safe='')
s = s.replace(
    '<!-- 请放一张你喜欢的 pikachu.gif 到同目录 -->\n          <img src="pikachu.gif" alt="Pikachu" class="pikachu-img">',
    '<!-- Avril 头像：内联 SVG，无需外部图片文件 -->\n          <img src="' + avatar_uri + '" alt="Avril" class="pikachu-img">'
)

# ---------- 2. 文案替换 ----------
repl = [
    ('皮卡丘的音乐站', 'Avril 的音乐站'),
    ('Pikachu Music Station', 'Avril Music Station'),
    ('Pikachu Music', 'Avril Music'),
    ('皮卡丘', 'Avril'),
    ('Pikachu', 'Avril'),
    ('pikachu-music-library-v1', 'avril-music-library-v1'),
    ('pikachu-music-lang', 'avril-music-lang'),
    ('pikachu-music-playlists-', 'avril-music-playlists-'),
]
for a, b in repl:
    s = s.replace(a, b)

# ---------- 3. 背景粒子改成粉色系、浅色背景上可见 ----------
s = s.replace('hue:200+Math.random()*120,', 'hue:310+Math.random()*50,')
s = s.replace('a:0.22+Math.random()*0.3', 'a:0.10+Math.random()*0.14')
s = s.replace('const light = Math.min(80, 60 + audioLevel*40);',
              'const light = Math.max(42, 52 - audioLevel*10);')
s = s.replace('ctx.strokeStyle=`rgba(120,160,255,${al})`;',
              'ctx.strokeStyle=`rgba(220,150,190,${al})`;')

# ---------- 4. 浅色主题覆盖层（插在 </style> 前，优先级最高） ----------
theme = r'''
    /* ============ Avril 浅色主题覆盖层 ============ */
    :root{
      --bg-dark:#fff6fa;
      --panel-glass:rgba(255,255,255,0.70);
      --panel-glass-soft:rgba(255,255,255,0.56);
      --accent:#ef9bc1;
      --accent-strong:#f6b8d4;
      --accent-pink:#ef9bc1;
      --accent-blue:#b7a4ec;
      --accent-green:#7fcbb6;
      --accent-red:#f29eac;
      --text-main:#5b4854;
      --text-sub:#9c8997;
      --border-subtle:rgba(224,188,210,0.55);
    }
    html,body{background:#fff6fa !important;color:#5b4854 !important;}
    #bg-canvas{
      background:radial-gradient(circle at 12% 0,#ffe3ef 0,transparent 55%),
                 radial-gradient(circle at 88% 100%,#eee4ff 0,transparent 60%),
                 #fff6fa !important;
    }
    .app{background:rgba(255,255,255,0.52) !important;border:1px solid rgba(224,188,210,0.45) !important;box-shadow:0 12px 36px rgba(210,160,190,0.20) !important;}
    header{background:linear-gradient(120deg,rgba(255,255,255,0.92),rgba(255,238,247,0.85)) !important;border:1px solid rgba(224,188,210,0.5) !important;box-shadow:0 8px 22px rgba(210,160,190,0.16) !important;}
    .pikachu-box{background:linear-gradient(135deg,#ffd9ea,#e7d6ff) !important;box-shadow:0 6px 16px rgba(220,170,200,0.32) !important;border:2px solid #fff !important;animation:pika-float 2.4s ease-in-out infinite;}
    .title-text h1{color:#7d4d6b !important;text-shadow:0 1px 2px rgba(255,255,255,0.9) !important;}
    .lang-toggle{border:1px solid rgba(224,188,210,0.6) !important;background:rgba(255,255,255,0.7) !important;}
    .lang-btn{color:#9c8997 !important;}
    .lang-btn.active{background:linear-gradient(135deg,#f6b8d4,#ef9bc1) !important;color:#fff !important;box-shadow:0 3px 8px rgba(239,155,193,0.4) !important;}
    .shortcut-toggle-btn{background:rgba(255,255,255,0.7) !important;color:#9c8997 !important;box-shadow:0 3px 8px rgba(210,160,190,0.18) !important;}
    .panel{background:var(--panel-glass-soft) !important;border:1px solid rgba(224,188,210,0.45) !important;box-shadow:0 10px 26px rgba(210,160,190,0.18) !important;}
    .panel::before{background:radial-gradient(circle at 0 0,rgba(255,255,255,0.7),transparent 60%) !important;}
    .chip{background:rgba(239,155,193,0.12) !important;color:#a17490 !important;border:1px solid rgba(224,188,210,0.5) !important;}
    .btn{background:linear-gradient(135deg,#f8c4db,#ef9bc1) !important;color:#fff !important;box-shadow:0 6px 14px rgba(239,155,193,0.35) !important;}
    .btn-secondary{background:linear-gradient(135deg,#d9cef6,#b7a4ec) !important;color:#fff !important;box-shadow:0 5px 12px rgba(183,164,236,0.32) !important;}
    .btn-ghost{background:transparent !important;border:1px solid rgba(224,188,210,0.7) !important;color:#9c8997 !important;}
    .btn:active{box-shadow:0 3px 8px rgba(210,160,190,0.25) !important;}
    .input{background:rgba(255,255,255,0.9) !important;color:#5b4854 !important;border:1px solid rgba(224,188,210,0.6) !important;}
    .input:focus{border-color:#ef9bc1 !important;box-shadow:0 0 0 2px rgba(239,155,193,0.22) !important;}
    .search-row{background:rgba(255,255,255,0.85) !important;border:1px solid rgba(224,188,210,0.6) !important;box-shadow:0 6px 16px rgba(210,160,190,0.16) !important;}
    .search-prefix{color:#ef9bc1 !important;text-shadow:none !important;}
    .source-chip{background:rgba(255,255,255,0.7) !important;border:1px solid rgba(224,188,210,0.5) !important;color:#7d6a76 !important;}
    .limit-row select{background:rgba(255,255,255,0.85) !important;border:1px solid rgba(224,188,210,0.55) !important;color:#5b4854 !important;}
    .search-mini-item{background:rgba(255,255,255,0.72) !important;border:1px solid rgba(224,188,210,0.35) !important;color:#5b4854 !important;}
    .search-mini-item:hover{background:rgba(255,235,245,0.95) !important;box-shadow:0 6px 14px rgba(210,160,190,0.2) !important;}
    .mini-badge{background:rgba(239,155,193,0.12) !important;border:1px solid rgba(224,188,210,0.5) !important;color:#9c8997 !important;}
    .player-panel{background:radial-gradient(circle at 50% -40%,rgba(255,214,234,0.35),transparent 60%),var(--panel-glass) !important;}
    .cover-wrapper{background:linear-gradient(135deg,#ffe3ef,#e9dcff) !important;box-shadow:0 10px 24px rgba(210,160,190,0.25) !important;}
    .cover-placeholder{color:#a17490 !important;}
    .cover-disc{border:10px solid rgba(255,255,255,0.85) !important;background:radial-gradient(circle,#f6d6e8 0,#fff 45%,#efd9f7 70%,#fff 100%) !important;}
    .cover-disc::before{background:radial-gradient(circle at 30% 0,#f6b8d4,#e79bc9,#c9a7ec) !important;}
    .cover-disc::after{background:#fff !important;}
    .source-pill{background:rgba(255,255,255,0.7) !important;border:1px solid rgba(224,188,210,0.5) !important;}
    .source-pill.source-netease{color:#e5738f !important;background:rgba(229,115,143,0.12) !important;}
    .source-pill.source-qq{color:#5aaebf !important;background:rgba(90,174,191,0.12) !important;}
    .source-pill.source-kuwo{color:#a97bc9 !important;background:rgba(169,123,201,0.12) !important;}
    .source-pill.source-joox{color:#4fae96 !important;background:rgba(79,174,150,0.12) !important;}
    .lossless-pill{border:1px solid rgba(127,203,182,0.7) !important;color:#3f9d86 !important;background:rgba(127,203,182,0.15) !important;}
    .status-pill{background:rgba(255,255,255,0.7) !important;border:1px solid rgba(224,188,210,0.5) !important;color:#9c8997 !important;}
    .progress-bar-wrapper{background:rgba(224,188,210,0.4) !important;}
    .progress-bar{background:linear-gradient(90deg,#f6b8d4,#ef9bc1,#b7a4ec) !important;}
    .progress-handle{background:#fff !important;border:2px solid #ef9bc1 !important;box-shadow:0 1px 5px rgba(210,160,190,0.4) !important;}
    .lyrics-container{background:radial-gradient(circle at 50% 0,rgba(255,222,238,0.35),transparent 60%),rgba(255,255,255,0.62) !important;border:1px solid rgba(224,188,210,0.45) !important;box-shadow:0 10px 26px rgba(210,160,190,0.16) !important;}
    .lyrics-container::before{opacity:0.22 !important;}
    .lyrics-container::after{opacity:0.30 !important;}
    .lyrics-title-line{color:#a17490 !important;}
    .lyrics-line{color:rgba(110,88,102,0.78) !important;}
    .lyrics-line.active{background:linear-gradient(120deg,#e5738f,#b7a4ec,#e5738f) !important;text-shadow:0 1px 3px rgba(255,255,255,0.9) !important;}
    .lyrics-empty{color:#9c8997 !important;}
    .playlist-panel{background:radial-gradient(circle at 100% -40%,rgba(224,208,255,0.35),transparent 60%),var(--panel-glass) !important;}
    .playlist-tabs{border:1px solid rgba(224,188,210,0.55) !important;background:rgba(255,255,255,0.65) !important;}
    .playlist-tab{color:#9c8997 !important;}
    .playlist-tab.active{background:linear-gradient(135deg,#d9cef6,#b7a4ec) !important;color:#fff !important;box-shadow:0 3px 8px rgba(183,164,236,0.35) !important;}
    .playlist-bar{background:linear-gradient(180deg,rgba(255,255,255,0.9),rgba(255,244,250,0.7)) !important;border-bottom:1px solid rgba(224,188,210,0.4) !important;}
    .playlist-select-tools select{background:rgba(255,255,255,0.85) !important;border:1px solid rgba(224,188,210,0.55) !important;color:#5b4854 !important;}
    .playmode-btn{background:rgba(255,255,255,0.7) !important;color:#9c8997 !important;box-shadow:0 2px 6px rgba(210,160,190,0.15) !important;}
    .playmode-btn.active{background:linear-gradient(135deg,#d9cef6,#b7a4ec) !important;color:#fff !important;box-shadow:0 3px 8px rgba(183,164,236,0.35) !important;}
    .track-item{background:rgba(255,255,255,0.68) !important;border:1px solid rgba(224,188,210,0.35) !important;color:#5b4854 !important;}
    .track-item:hover{background:rgba(255,235,245,0.95) !important;box-shadow:0 6px 14px rgba(210,160,190,0.2) !important;}
    .track-item.playing{border-color:#ef9bc1 !important;box-shadow:0 0 12px rgba(239,155,193,0.45) !important;}
    .btn-fav-active{background:linear-gradient(135deg,#f8a8b8,#f29eac) !important;color:#fff !important;box-shadow:0 3px 10px rgba(242,158,172,0.45) !important;}
    footer{color:#a899a3 !important;}
    #toast{background:rgba(255,255,255,0.95) !important;border:1px solid rgba(224,188,210,0.6) !important;color:#5b4854 !important;box-shadow:0 8px 22px rgba(210,160,190,0.25) !important;}
    .ripple-circle{border:2px solid rgba(239,155,193,0.75) !important;box-shadow:0 0 12px rgba(239,155,193,0.6) !important;background:radial-gradient(circle,rgba(255,230,242,0.5),rgba(239,155,193,0)) !important;}
    .ripple-circle-inner{border:1px solid rgba(183,164,236,0.8) !important;box-shadow:0 0 12px rgba(183,164,236,0.6) !important;background:radial-gradient(circle,rgba(240,235,255,0.5),rgba(183,164,236,0)) !important;}
    .search-results-mini::-webkit-scrollbar-track,.playlist-main::-webkit-scrollbar-track,.lyrics-container::-webkit-scrollbar-track{background:rgba(224,188,210,0.2) !important;}
    .search-results-mini::-webkit-scrollbar-thumb,.playlist-main::-webkit-scrollbar-thumb,.lyrics-container::-webkit-scrollbar-thumb{background:linear-gradient(180deg,#f6b8d4,#c9a7ec) !important;box-shadow:none !important;}
    .search-results-mini,.playlist-main,.lyrics-container{scrollbar-color:#e8a8c8 rgba(224,188,210,0.2) !important;}
    .modal-backdrop{background:rgba(90,72,84,0.35) !important;}
    .modal{background:rgba(255,255,255,0.96) !important;border:1px solid rgba(224,188,210,0.6) !important;box-shadow:0 16px 36px rgba(160,120,150,0.28) !important;color:#5b4854 !important;}
    .modal-title-icon{background:linear-gradient(135deg,#ffd9ea,#e7d6ff) !important;box-shadow:0 3px 8px rgba(239,155,193,0.3) !important;}
    .modal-close-btn{color:#a899a3 !important;}
    .modal input{background:rgba(255,255,255,0.95) !important;border:1px solid rgba(224,188,210,0.6) !important;color:#5b4854 !important;}
    .shortcut-card{background:rgba(255,255,255,0.75) !important;border:1px solid rgba(224,188,210,0.45) !important;}
    .shortcut-key kbd{border:1px solid rgba(224,188,210,0.7) !important;background:rgba(255,235,245,0.8) !important;color:#7d6a76 !important;}
'''
s = s.replace('  </style>', theme + '  </style>', 1)

open(P, 'w', encoding='utf-8').write(s)
print('完成：', orig_len, '->', len(s), '字节')
for k in ['Avril 的音乐站', 'Avril Music Station', 'avril-music-library-v1', 'data:image/svg+xml', 'Avril 浅色主题覆盖层']:
    print(k, '=>', s.count(k))
