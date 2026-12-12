/* مِداد — محرر الكود داخل الدرس */
(function () {
  'use strict';
  function esc(s) { return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
  function wrap(cls, t) { return '<span class="tok-' + cls + '">' + esc(t) + '</span>'; }

  var JS_KW = /^(const|let|var|function|return|if|else|for|while|do|switch|case|break|continue|new|class|extends|super|this|typeof|instanceof|in|of|try|catch|finally|throw|async|await|yield|import|export|default|from|delete|void|null|undefined|true|false)$/;
  var PY_KW = /^(def|class|return|if|elif|else|for|while|break|continue|import|from|as|with|try|except|finally|raise|pass|in|is|not|and|or|None|True|False|lambda|global|nonlocal|assert|yield|del|async|await)$/;

  function hlJS(code) {
    var re = /(\/\/[^\n]*|\/\*[\s\S]*?\*\/)|(`(?:[^`\\]|\\[\s\S])*`|"(?:[^"\\\n]|\\.)*"|'(?:[^'\\\n]|\\.)*')|(\b\d+(?:\.\d+)?\b)|([A-Za-z_$][\w$]*)|([{}()\[\];,.])/g;
    return code.replace(re, function (m, com, str, num, word, punc) {
      if (com) return wrap('com', m);
      if (str) return wrap('str', m);
      if (num) return wrap('num', m);
      if (word) return JS_KW.test(word) ? wrap('kw', m) : m;
      return wrap('punc', m);
    });
  }
  function hlPY(code) {
    var re = /(#[^\n]*)|('''[\s\S]*?'''|"""[\s\S]*?"""|'(?:[^'\\\n]|\\.)*'|"(?:[^"\\\n]|\\.)*")|(\b\d+(?:\.\d+)?\b)|([A-Za-z_]\w*)/g;
    return code.replace(re, function (m, com, str, num, word) {
      if (com) return wrap('com', m);
      if (str) return wrap('str', m);
      if (num) return wrap('num', m);
      if (word) return PY_KW.test(word) ? wrap('kw', m) : m;
      return m;
    });
  }
  function hlHTML(code) {
    var out = '', i = 0, re = /<!--[\s\S]*?-->|<\/?[a-zA-Z][^>]*>/g, m;
    while ((m = re.exec(code))) {
      out += esc(code.slice(i, m.index));
      var tag = m[0];
      if (tag.indexOf('<!--') === 0) { out += wrap('com', tag); }
      else {
        var mm = /^(<\/?)([a-zA-Z][\w:-]*)/.exec(tag);
        out += wrap('punc', mm[1]) + wrap('tag', mm[2]);
        var rest = tag.slice(mm[0].length);
        out += rest.replace(/([\w:-]+)(\s*=\s*)("[^"]*"|'[^']*')?/g, function (a, name, eq, val) {
          return wrap('attr', name) + eq + (val ? wrap('str', val) : '');
        });
      }
      i = m.index + tag.length;
    }
    return out + esc(code.slice(i));
  }
  function hlCSS(code) {
    var depth = 0, mode = 'sel';
    return esc(code).replace(/(\/\*[\s\S]*?\*\/)|("[^"]*"|'[^']*')|(@[\w-]+)|(-?\d+(?:\.\d+)?(?:px|rem|em|%|vh|vw|s|ms|fr|ch)?)|([.#]?-?[a-zA-Z][\w-]*)|([{}:;])/g,
      function (m, com, str, at, num, word, punc) {
        if (com) return '<span class="tok-com">' + m + '</span>';
        if (str) return '<span class="tok-str">' + m + '</span>';
        if (at) return '<span class="tok-kw">' + m + '</span>';
        if (num) return '<span class="tok-num">' + m + '</span>';
        if (punc) { if (m === '{') { depth++; mode = 'prop'; } else if (m === '}') { depth--; mode = 'sel'; } else if (m === ':') mode = 'val'; else if (m === ';') mode = 'prop'; return '<span class="tok-punc">' + m + '</span>'; }
        if (word) {
          if (mode === 'sel' || /^\s*[{,]/.test(code.slice(code.indexOf(m, 0) + m.length, 0))) return '<span class="tok-sel">' + m + '</span>';
          if (mode === 'prop') return '<span class="tok-prop">' + m + '</span>';
          return '<span class="tok-builtin">' + m + '</span>';
        }
        return m;
      });
  }
  function highlight(code, lang) {
    if (lang === 'html') return hlHTML(code);
    if (lang === 'css') return hlCSS(code);
    if (lang === 'py') return hlPY(code);
    return hlJS(code);
  }

  var CSS_DEMO = '<h1>تجربة سريعة</h1><p class="card">هذا صندوق تجربة. عدّل CSS وشاهد النتيجة.</p><button>زر</button>';

  document.querySelectorAll('.editor').forEach(function (ed) {
    var lang = ed.getAttribute('data-lang');
    var runnable = ed.getAttribute('data-run') === '1';
    var ta = ed.querySelector('textarea');
    var pre = ed.querySelector('.hl');
    var out = ed.querySelector('.out');
    var btn = ed.querySelector('.run');

    function paint() {
      pre.innerHTML = highlight(ta.value, lang) + '\n';
      pre.scrollTop = ta.scrollTop; pre.scrollLeft = ta.scrollLeft;
    }
    ta.addEventListener('input', paint);
    ta.addEventListener('scroll', function () { pre.scrollTop = ta.scrollTop; pre.scrollLeft = ta.scrollLeft; });
    ta.addEventListener('keydown', function (e) {
      if (e.key === 'Tab') {
        e.preventDefault();
        var s = ta.selectionStart, epos = ta.selectionEnd;
        ta.value = ta.value.slice(0, s) + '  ' + ta.value.slice(epos);
        ta.selectionStart = ta.selectionEnd = s + 2;
        paint();
      }
    });

    function srcdoc() {
      var code = ta.value;
      if (lang === 'html') return code;
      if (lang === 'css') return '<!DOCTYPE html><meta charset="utf-8"><style>body{font-family:system-ui,"Segoe UI",sans-serif;padding:14px;margin:0;color:#111;background:#fff}h1{font-size:20px}button{padding:8px 14px;border:1px solid #ccc;border-radius:6px;background:#f6f6f6}</style><style>' + code + '</style>' + CSS_DEMO;
      return '<!DOCTYPE html><meta charset="utf-8"><style>body{font-family:ui-monospace,Menlo,monospace;font-size:12.5px;padding:10px;margin:0;background:#0b1016;color:#cfe3da}pre{white-space:pre-wrap;margin:0}</style><pre id="o"></pre><script>' +
        'var o=document.getElementById("o");function p(t,c){var s=document.createElement("span");s.textContent=t+"\\n";if(c)s.style.color=c;o.appendChild(s);}' +
        'console.log=function(){p(Array.prototype.map.call(arguments,function(a){try{return typeof a==="object"?JSON.stringify(a):String(a)}catch(e){return String(a)}}).join(" "))};' +
        'console.error=function(){p("✗ "+Array.prototype.join.call(arguments," "),"#ff8a7a")};' +
        'window.onerror=function(m){p("✗ "+m,"#ff8a7a")};' +
        'try{' + code + '}catch(e){p("✗ "+e.message,"#ff8a7a")}' +
        '<\/script>';
    }
    function clearOut() { out.innerHTML = ''; out.className = 'out' + (lang === 'js' ? ' term' : ''); }
    function renderHTML(html) {
      clearOut();
      var root = out.shadowRoot || out.attachShadow({ mode: 'open' });
      root.innerHTML = '<style>body,html{margin:0;padding:14px;font-family:system-ui,"Segoe UI",sans-serif;color:#111;background:#fff;font-size:14px;line-height:1.6}h1{font-size:20px;margin:0 0 8px}button{padding:7px 12px;border:1px solid #ccc;border-radius:6px;background:#f4f4f4}</style>' + html;
    }
    function renderCSS(css) {
      clearOut();
      var root = out.shadowRoot || out.attachShadow({ mode: 'open' });
      root.innerHTML = '<style>html,body{margin:0;padding:14px;font-family:system-ui,"Segoe UI",sans-serif;color:#111;background:#fff;font-size:14px;line-height:1.6}h1{font-size:20px;margin:0 0 8px}button{padding:7px 12px;border:1px solid #ccc;border-radius:6px;background:#f4f4f4}</style><style>' + css + '</style>' + CSS_DEMO;
    }
    function renderJS(code) {
      clearOut();
      var pre = document.createElement('pre');
      pre.style.margin = '0';
      out.appendChild(pre);
      function line(t, color) {
        var sp = document.createElement('span');
        sp.textContent = t + '\n';
        if (color) sp.style.color = color;
        pre.appendChild(sp);
      }
      var shim = {
        log: function () { line(Array.prototype.map.call(arguments, function (a) {
          try { return typeof a === 'object' && a !== null ? JSON.stringify(a) : String(a); } catch (e) { return String(a); }
        }).join(' ')); },
        warn: function () { line('⚠ ' + Array.prototype.join.call(arguments, ' '), '#ffc857'); },
        error: function () { line('✗ ' + Array.prototype.join.call(arguments, ' '), '#ff8a7a'); },
        table: function (v) { line(JSON.stringify(v, null, 1)); }
      };
      try {
        new Function('console', '"use strict";\n' + code)(shim);
      } catch (e) {
        line('✗ ' + e.name + ': ' + e.message, '#ff8a7a');
      }
      try { var g = window.Midad; if (g && g.game) { g.game.runs = (g.game.runs || 0) + 1; g.save(); } } catch (e) {}
    }
    function run() {
      if (lang === 'html') renderHTML(ta.value);
      else if (lang === 'css') renderCSS(ta.value);
      else if (lang === 'js') renderJS(ta.value);
    }
    if (runnable && btn) {
      btn.addEventListener('click', function () { run(); btn.textContent = '▶ تشغيل'; });
      run();
    }
    paint();
  });
})();
