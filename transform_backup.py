# -*- coding: utf-8 -*-
"""在 Avril 音乐站基础上加入"静态 JSON 歌单备份"能力。"""
import io, sys

p = 'index.html'
s = io.open(p, encoding='utf-8').read()

def rep(old, new, label, count=1):
    global s
    n = s.count(old)
    if n != count:
        print('FAIL [%s] expect %d got %d' % (label, count, n))
        sys.exit(1)
    s = s.replace(old, new, count)
    print('OK   [%s]' % label)

# ---------- 1. 顶部加备份/恢复按钮 UI ----------
anchor = '''        <button id="shortcut-toggle-btn" class="shortcut-toggle-btn ripple-target" title="快捷键说明">⌨️</button>
      </div>
    </header>'''
ui = '''        <button id="shortcut-toggle-btn" class="shortcut-toggle-btn ripple-target" title="快捷键说明">⌨️</button>
        <div class="library-actions">
          <button id="backup-btn" class="btn backup-btn ripple-target" title="备份收藏到文件">💾 备份收藏</button>
          <button id="restore-btn" class="btn restore-btn ripple-target" title="从文件恢复收藏">📂 恢复收藏</button>
          <input id="restore-input" type="file" accept="application/json,.json" style="display:none;" />
        </div>
      </div>
    </header>'''
rep(anchor, ui, 'header backup buttons')

# ---------- 2. 样式（追加到 style 结束前） ----------
css = '''
    /* ===== 收藏备份 / 恢复按钮（浅色少女风） ===== */
    .library-actions{display:flex;gap:8px;align-items:center;flex-wrap:wrap;}
    .library-actions .btn{font-size:13px;padding:8px 14px;border-radius:999px;white-space:nowrap;}
    .backup-btn{background:linear-gradient(135deg,#ffd9ea,#ffe9f3) !important;color:#b0568a !important;border:1.5px solid #ffc4dd !important;font-weight:600;box-shadow:0 3px 10px rgba(230,150,190,0.18);}
    .backup-btn:hover{background:linear-gradient(135deg,#ffc9e0,#ffe0ef) !important;transform:translateY(-1px);}
    .restore-btn{background:linear-gradient(135deg,#e7d6ff,#f3e9ff) !important;color:#7d5aa6 !important;border:1.5px solid #d9c2f5 !important;font-weight:600;box-shadow:0 3px 10px rgba(180,150,220,0.18);}
    .restore-btn:hover{background:linear-gradient(135deg,#dcc4fb,#ede0ff) !important;transform:translateY(-1px);}
    @media(max-width:640px){
      .library-actions{width:100%;justify-content:center;}
      .library-actions .btn{flex:1;text-align:center;}
    }
'''
rep('</style>', css + '</style>', 'backup button css')

# ---------- 3. i18n 文案（中文） ----------
rep('        toastPlaylistExported:"已导出歌单文件。",',
    '        toastPlaylistExported:"备份文件已下载，请把 library.json 覆盖到仓库，永久保存。",\n'
    '        backupBtn:"备份收藏",\n'
    '        restoreBtn:"恢复收藏",\n'
    '        toastBackupReminder:"收藏最近有变动，记得点「备份收藏」保存哦～",',
    'zh i18n')

# ---------- 4. i18n 文案（英文） ----------
rep('        toastPlaylistExported:"Playlist file exported.",',
    '        toastPlaylistExported:"Backup downloaded. Replace library.json in the repo to save forever.",\n'
    '        backupBtn:"Backup",\n'
    '        restoreBtn:"Restore",\n'
    '        toastBackupReminder:"Favorites changed recently — tap Backup to save them.",',
    'en i18n')

# ---------- 5. 导出文件名固定为 library.json ----------
rep("      const date=new Date().toISOString().slice(0,10);\n      a.href=url;\n      a.download='avril-music-playlists-'+date+'.json';",
    "      payload.savedAt=new Date().toISOString();\n      const blob2=new Blob([JSON.stringify(payload,null,2)],{type:'application/json;charset=utf-8'});\n      const url2=URL.createObjectURL(blob2);\n      a.href=url2;\n      a.download='library.json';",
    'export filename library.json')
# 清理原来的 blob/url 创建（保留但被覆盖，改用更干净的方式）
rep("      const blob=new Blob([JSON.stringify(payload,null,2)],{type:'application/json;charset=utf-8'});\n      const url=URL.createObjectURL(blob);\n", "", 'remove old blob')

# ---------- 6. saveLibraryToStorage 里记录变动时间 ----------
rep('''    function saveLibraryToStorage(){
      try{
        localStorage.setItem(LIBRARY_STORAGE_KEY, JSON.stringify(getLibrarySnapshot()));
      }catch(e){''',
    '''    const BACKUP_META_KEY='avril-music-backup-meta';
    function markLibraryChanged(){
      try{
        let meta={};
        try{meta=JSON.parse(localStorage.getItem(BACKUP_META_KEY)||'{}');}catch(e){}
        meta.lastChange=Date.now();
        localStorage.setItem(BACKUP_META_KEY,JSON.stringify(meta));
      }catch(e){}
    }
    function markLibraryBackedUp(){
      try{
        let meta={};
        try{meta=JSON.parse(localStorage.getItem(BACKUP_META_KEY)||'{}');}catch(e){}
        meta.lastBackup=Date.now();
        localStorage.setItem(BACKUP_META_KEY,JSON.stringify(meta));
      }catch(e){}
    }
    function saveLibraryToStorage(){
      try{
        localStorage.setItem(LIBRARY_STORAGE_KEY, JSON.stringify(getLibrarySnapshot()));
        markLibraryChanged();
      }catch(e){''',
    'saveLibraryToStorage mark change')

# ---------- 7. 导出成功后记录备份时间 ----------
rep("      showToast(t('toastPlaylistExported'));\n    }",
    "      markLibraryBackedUp();\n      showToast(t('toastPlaylistExported'));\n    }",
    'export mark backup', count=1)

# ---------- 8. 新增：从仓库 JSON 加载 + 备份提醒 ----------
rep('''    // ===================== 初始化 =====================''',
    '''    // ===================== 仓库共享歌单 / 备份提醒 =====================
    async function loadSharedLibrary(){
      // 只在本地库完全为空时导入仓库主备份，避免覆盖用户自己的收藏
      if(state.favorites.length || state.playlists.length) return;
      try{
        const resp=await fetch('library.json?t='+Date.now(),{cache:'no-store'});
        if(!resp.ok) return;
        const data=await resp.json();
        if(!data || typeof data!=='object') return;
        const stat=importPlaylistData(data);
        if(!stat.empty){
          // 数据本来就来自仓库，视为已备份，不触发提醒
          markLibraryBackedUp();
          console.log('[Avril] shared library loaded:',stat);
        }
      }catch(e){
        console.warn('[Avril] load shared library skipped:',e);
      }
    }

    function checkBackupReminder(){
      try{
        const meta=JSON.parse(localStorage.getItem(BACKUP_META_KEY)||'{}');
        if(!meta.lastChange) return;
        const lastBackup=meta.lastBackup||0;
        const week=7*24*60*60*1000;
        if(meta.lastChange-lastBackup>week){
          setTimeout(()=>showToast(t('toastBackupReminder')),1800);
        }
      }catch(e){}
    }

    // ===================== 初始化 =====================''',
    'add loadSharedLibrary + reminder')

# ---------- 9. init 改为 async，加载仓库数据 ----------
rep('''    function init(){
      setupDOM();
      try{const lg=localStorage.getItem('avril-music-lang'); if(lg)state.language=lg;}catch(e){}
      loadLibraryFromStorage();
      setupParticles();''',
    '''    async function init(){
      setupDOM();
      try{const lg=localStorage.getItem('avril-music-lang'); if(lg)state.language=lg;}catch(e){}
      loadLibraryFromStorage();
      await loadSharedLibrary();
      setupParticles();''',
    'init async + load shared')
rep('''      dom.audio.volume=parseFloat(dom.volumeSlider.value);
    }''',
    '''      dom.audio.volume=parseFloat(dom.volumeSlider.value);
      checkBackupReminder();
    }''',
    'init call reminder')

# ---------- 10. setupDOM 注册新按钮 ----------
rep("      dom.exportPlaylistBtn=$('export-playlist-btn');",
    "      dom.exportPlaylistBtn=$('export-playlist-btn');\n"
    "      dom.backupBtn=$('backup-btn');\n"
    "      dom.restoreBtn=$('restore-btn');\n"
    "      dom.restoreInput=$('restore-input');",
    'setupDOM new refs')

# ---------- 11. setupEvents 绑定新按钮 ----------
rep("      dom.exportPlaylistBtn.addEventListener('click',exportPlaylistData);",
    "      dom.exportPlaylistBtn.addEventListener('click',exportPlaylistData);\n"
    "      if(dom.backupBtn) dom.backupBtn.addEventListener('click',exportPlaylistData);\n"
    "      if(dom.restoreBtn) dom.restoreBtn.addEventListener('click',()=>dom.restoreInput.click());\n"
    "      if(dom.restoreInput) dom.restoreInput.addEventListener('change',handleImportPlaylistFile);",
    'setupEvents new bindings')

# ---------- 12. 恢复按钮 i18n 也要更新（data-i18n 属性） ----------
# 按钮用 title 属性写死中文即可，跨语言时由 t() 文案提示；此处不强依赖

io.open(p,'w',encoding='utf-8').write(s)
print('DONE  %d chars' % len(s))
