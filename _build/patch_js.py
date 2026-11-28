# Aplica las mejoras a assets/tool.js y desactiva la guía genérica de assets/enhance.js
import os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')); os.chdir(ROOT)
def rd(p): return open(p, encoding='utf-8').read()
def wr(p, s): open(p, 'w', encoding='utf-8', newline='\n').write(s)

p = 'assets/tool.js'; s = rd(p); o = s
def sub_exact(old, new):
    global s
    if old in s: s = s.replace(old, new, 1); return True
    print('NO ENCONTRADO:', old[:70]); return False

sub_exact("else if(type==='upper')r=s.toUpperCase();", "else if(type==='upper')r=aqCases(s);")
sub_exact("else if(type==='clean')r=s.replace(/[ \\t]+/g,' ').replace(/\\n\\s*\\n+/g,'\\n').trim();", "else if(type==='clean')r=aqClean(s);")
s, n = re.subn(r"else if\(type==='compare'\)\{.*?Coinciden: \$\{A\.filter\(x=>B\.includes\(x\)\)\.length\}`\}", "else if(type==='compare')r=aqCompare(s);", s, count=1, flags=re.S); print('compare', n)
s, n = re.subn(r"else if\(type==='lorem'\)r='Lorem ipsum dolor sit amet, consectetur adipiscing elit\. '\.repeat\([^;]*;", "else if(type==='lorem')r=aqLorem(s);", s, count=1); print('lorem', n)
sub_exact("else if(type==='markdown')r=s;", "else if(type==='markdown')r=aqMd(s);")
s, n = re.subn(r"else if\(type==='cron'\)\{const \[min='\*'.*?weekdays at 09:00'\}", "else if(type==='cron')r=aqCron(s);", s, count=1, flags=re.S); print('cron', n)
s, n = re.subn(r"else if\(type==='passphrase'\)r=Array\.from\(\{length:5\}.*?\.join\('-'\);", "else if(type==='passphrase')r=aqPassphrase(s);", s, count=1); print('passphrase', n)
s, n = re.subn(r"else if\(type==='color'\|\|type==='gradient'\|\|type==='colorpalette'\)r=.*?:hex\(\);", "else if(type==='color')r=aqColor(s);else if(type==='gradient')r=aqGradient(s);else if(type==='colorpalette')r=aqPalette(s);", s, count=1); print('color', n)
s, n = re.subn(r"else if\(type==='formatcss'\)r=s\.replace\(/.*?'\$1\\n'\);", "else if(type==='formatcss')r=aqFormatCss(s);", s, count=1); print('css', n)
s = s.replace("r=aqFormatCss(s);,])\\s*/g,'$1\\n');", "r=aqFormatCss(s);")
s, n = re.subn(r"else if\(type==='formath'\)r=s\.replace\([^;]*;", "else if(type==='formath')r=aqFormatHtml(s);", s, count=1); print('html', n)
s, n = re.subn(r"else if\(type==='jsonread'\)\{try\{r=JSON\.stringify\(JSON\.parse\(s\),null,2\)\}catch\(e\)\{r='JSON no válido: '\+e\.message\}\}", "else if(type==='jsonread'){try{r=aqJsonRead(s)}catch(e){r='JSON no válido: '+e.message}}", s, count=1); print('jsonread', n)
s, n = re.subn(r"else if\(type==='regexgen'\)\{.*?'Tipos: email, telefono, numero, palabra'\}", "else if(type==='regexgen')r=aqRegexGen(s);", s, count=1, flags=re.S); print('regexgen', n)
s, n = re.subn(r"else if\(type==='http'\)\{const c=\{.*?'Código no encontrado'\}", "else if(type==='http')r=aqHttp(s);", s, count=1, flags=re.S); print('http', n)
# Pistas de entrada coherentes con el nuevo comportamiento
s = s.replace("colorpalette:['Paleta / Palette','Pulsa Ejecutar para generar una paleta.','Genera cinco colores listos para usar.']",
              "colorpalette:['Color base (opcional)','#10b981','Escribe un color HEX o déjalo vacío para empezar con uno aleatorio.']")
s = s.replace("color:['Color opcional / Optional color','#10b981','Déjalo vacío para generar un color aleatorio.']",
              "color:['Color HEX (opcional)','#10b981','Escribe un color HEX para ver su RGB y HSL, o déjalo vacío para generar uno aleatorio.']")
s = s.replace("passphrase:['Número de palabras / Number of words','5','Indica cuántas palabras quieres generar.']",
              "passphrase:['Número de palabras','5','Indica entre 3 y 10 palabras. Para una clave maestra, usa 7 o más.']")
if 'AQ helpers v40' not in s:
    s = s.rstrip() + '\n' + rd('_build/tool_helpers.js')
else:
    s = re.sub(r'\n/\* ==== AQ helpers v40.*', lambda m: '\n' + rd('_build/tool_helpers.js'), s, flags=re.S)
if s != o: wr(p, s); print('tool.js actualizado')

# enhance.js: no inyectar la guía genérica si la página tiene contenido propio
p = 'assets/enhance.js'; s = rd(p)
old = "function addGuide(){const app=$('#tool-app');if(!app||document.querySelector('#aq-guide'))return;"
new = "function addGuide(){const app=$('#tool-app');if(!app||document.querySelector('#aq-guide')||document.querySelector('#aq-unique'))return;"
if old in s: s = s.replace(old, new, 1); wr(p, s); print('enhance.js actualizado')
elif new in s: print('enhance.js ya estaba')
else: print('NO ENCONTRADO addGuide')
