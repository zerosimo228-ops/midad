"""تلوين الكود وقت البناء (بدون مكتبات خارجية)."""
import html, re

def esc(s):
    return html.escape(s, quote=False)

def span(cls, text):
    return '<span class="tok-%s">%s</span>' % (cls, esc(text))

JS_KW = """const let var function return if else for while do switch case break continue new class
extends super this typeof instanceof in of try catch finally throw async await yield import export
default from delete void null undefined true false""".split()
PY_KW = """def class return if elif else for while break continue import from as with try except finally
raise pass in is not and or None True False lambda global nonlocal assert yield del async await""".split()
PY_BI = """print len range str int float list dict set tuple bool sum min max sorted enumerate zip open
type isinstance input abs round map filter any all""".split()

def hl_js(code):
    pat = re.compile(r"""(?P<com>//[^\n]*|/\*[\s\S]*?\*/)|(?P<str>`(?:[^`\\]|\\[\s\S])*`|"(?:[^"\\\n]|\\.)*"|'(?:[^'\\\n]|\\.)*')|(?P<num>\b\d+(?:\.\d+)?\b)|(?P<kw>\b(?:%s)\b)|(?P<fn>[A-Za-z_$][\w$]*(?=\s*\())|(?P<punc>[{}()\[\];,])""" % '|'.join(JS_KW))
    out, i = [], 0
    for m in pat.finditer(code):
        out.append(esc(code[i:m.start()]))
        k = m.lastgroup
        cls = {'com':'com','str':'str','num':'num','kw':'kw','fn':'fn','punc':'punc'}[k]
        out.append(span(cls, m.group()))
        i = m.end()
    out.append(esc(code[i:]))
    return ''.join(out)

def hl_py(code):
    pat = re.compile(r"""(?P<com>#[^\n]*)|(?P<str>[rbfu]{0,2}(?:'''[\s\S]*?'''|\"\"\"[\s\S]*?\"\"\"|'(?:[^'\\\n]|\\.)*'|"(?:[^"\\\n]|\\.)*"))|(?P<dec>^[ \t]*@[\w.]+)|(?P<num>\b\d+(?:\.\d+)?\b)|(?P<kw>\b(?:%s)\b)|(?P<bi>\b(?:%s)\b(?=\())|(?P<fn>\b[A-Za-z_]\w*(?=\())""" % ('|'.join(PY_KW), '|'.join(PY_BI)), re.M)
    out, i = [], 0
    for m in pat.finditer(code):
        out.append(esc(code[i:m.start()]))
        k = m.lastgroup
        cls = {'com':'com','str':'str','num':'num','kw':'kw','bi':'builtin','fn':'fn','dec':'attr'}[k]
        out.append(span(cls, m.group()))
        i = m.end()
    out.append(esc(code[i:]))
    return ''.join(out)

def hl_html(code):
    out, i = [], 0
    tag_re = re.compile(r'<!--[\s\S]*?-->|<!DOCTYPE[^>]*>|</?[a-zA-Z][^>]*>', re.I)
    attr_re = re.compile(r'([\w:-]+)(\s*=\s*)("[^"]*"|\'[^\']*\'|[^\s>]+)?')
    for m in tag_re.finditer(code):
        out.append(esc(code[i:m.start()]))
        tok = m.group()
        if tok.startswith('<!--') or tok.lower().startswith('<!doctype'):
            out.append(span('com', tok))
        else:
            mm = re.match(r'(</?)([a-zA-Z][\w:-]*)', tok)
            rest = tok[mm.end():]
            out.append('<span class="tok-punc">%s</span>%s' % (esc(mm.group(1)), span('tag', mm.group(2))))
            pos = 0
            for a in attr_re.finditer(rest):
                out.append(esc(rest[pos:a.start()]))
                out.append(span('attr', a.group(1)))
                out.append(esc(a.group(2)))
                if a.group(3):
                    out.append(span('str', a.group(3)))
                pos = a.end()
            out.append(esc(rest[pos:]))
        i = m.end()
    out.append(esc(code[i:]))
    return ''.join(out)

def hl_css(code):
    pat = re.compile(r"""(?P<com>/\*[\s\S]*?\*/)|(?P<str>"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*')|(?P<at>@[\w-]+)|(?P<hex>#[0-9a-fA-F]{3,8}\b)|(?P<num>-?\d+(?:\.\d+)?(?:px|rem|em|%|vh|vw|s|ms|fr|ch)?)|(?P<id>[.#]?-?[a-zA-Z][\w-]*)|(?P<punc>[{}:;,()>+~*])""")
    out, i, depth = [], 0, 0
    toks = list(pat.finditer(code))
    mode = 'sel'
    for n, m in enumerate(toks):
        out.append(esc(code[i:m.start()]))
        k, t = m.lastgroup, m.group()
        if k == 'com': out.append(span('com', t))
        elif k == 'str': out.append(span('str', t))
        elif k == 'at': out.append(span('kw', t))
        elif k in ('num', 'hex'): out.append(span('num', t))
        elif k == 'punc':
            if t == '{': depth += 1; mode = 'prop'
            elif t == '}': depth = max(0, depth - 1); mode = 'sel'
            elif t == ':' and depth: mode = 'val'
            elif t == ';': mode = 'prop'
            out.append(span('punc', t))
        elif k == 'id':
            nxt = code[m.end():m.end()+12]
            if mode == 'sel' or re.match(r'\s*[{,]', nxt):
                out.append(span('sel', t))
            elif mode == 'prop' and re.match(r'\s*:', nxt):
                out.append(span('prop', t))
            else:
                out.append(span('builtin', t))
        i = m.end()
    out.append(esc(code[i:]))
    return ''.join(out)

def highlight(code, lang):
    code = code.strip('\n')
    if lang in ('html', 'xml'):
        return hl_html(code)
    if lang == 'css':
        return hl_css(code)
    if lang in ('js', 'javascript'):
        return hl_js(code)
    if lang in ('py', 'python'):
        return hl_py(code)
    if lang == 'bash':
        return hl_bash(code)
    return esc(code)

def hl_bash(code):
    out, i = [], 0
    for m in re.finditer(r'(#[^\n]*)|(\'[^\']*\'|"[^"]*")', code):
        out.append(esc(code[i:m.start()]))
        out.append(span('com' if m.group(1) else 'str', m.group()))
        i = m.end()
    out.append(esc(code[i:]))
    return ''.join(out)
