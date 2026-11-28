
/* ==== AQ helpers v40: mejoras de herramientas de texto, color y desarrollo ==== */
function aqCases(s){
 const lower=s.toLowerCase();
 const title=lower.replace(/(^|[\s(¿¡"'«-])(\p{L})/gu,(m,a,b)=>a+b.toUpperCase());
 const sentence=lower.replace(/(^\s*|[.!?]\s+|\n\s*)([¿¡"«(]*)(\p{L})/gu,(m,a,p,b)=>a+p+b.toUpperCase());
 return `MAYÚSCULAS:\n${s.toUpperCase()}\n\nminúsculas:\n${lower}\n\nTipo Título:\n${title}\n\nTipo oración:\n${sentence}`;
}
function aqClean(s){
 let join=false;
 if(/^---unir\s*\n/i.test(s)){join=true;s=s.replace(/^---unir\s*\n/i,'');}
 let r=s.replace(/[ \t]+/g,' ').replace(/ *\n */g,'\n').replace(/\n{2,}/g,'\n').trim();
 if(join)r=r.replace(/-\n(?=\p{Ll})/gu,'').replace(/\n/g,' ');
 return r;
}
function aqCompare(s){
 const parts=s.split(/\r?\n---\r?\n/);
 if(parts.length<2)return 'Separa los dos textos con una línea que contenga solo ---';
 const A=parts[0].split(/\r?\n/),B=parts[1].split(/\r?\n/);
 const onlyA=A.filter(x=>!B.includes(x)),onlyB=B.filter(x=>!A.includes(x)),both=A.filter(x=>B.includes(x));
 const list=a=>a.length?a.map(x=>'  '+(x===''?'(línea vacía)':x)).join('\n'):'  (ninguna)';
 return `Líneas en A: ${A.length} · Líneas en B: ${B.length} · Coinciden: ${both.length}\n\nSolo en A (${onlyA.length}):\n${list(onlyA)}\n\nSolo en B (${onlyB.length}):\n${list(onlyB)}`;
}
function aqLorem(n){
 const S=['Lorem ipsum dolor sit amet, consectetur adipiscing elit.','Integer facilisis, justo at feugiat consequat, velit sem malesuada erat.','Sed luctus neque libero vitae purus.','Curabitur ut ligula non massa tincidunt efficitur.','Nullam varius, turpis et commodo pharetra, est eros bibendum elit.','Aenean nec arcu vel augue posuere blandit.','Donec euismod sapien at nisl dictum, a gravida orci volutpat.','Vivamus in nunc quis magna faucibus tristique.','Phasellus porta lectus sit amet sem feugiat, nec mattis nibh congue.','Maecenas sed diam eget risus varius blandit sit amet non magna.','Praesent commodo cursus magna, vel scelerisque nisl consectetur et.','Cras mattis consectetur purus sit amet fermentum.','Etiam porta sem malesuada magna mollis euismod.','Morbi leo risus, porta ac consectetur ac, vestibulum at eros.'];
 n=Math.max(1,Math.min(10,Number(n)||3));
 const out=[];
 for(let p=0;p<n;p++){const len=4+Math.floor(Math.random()*3);const ss=[];for(let i=0;i<len;i++)ss.push(S[(p===0&&i===0)?0:1+Math.floor(Math.random()*(S.length-1))]);out.push(ss.join(' '));}
 return out.join('\n\n');
}
function aqMd(src){
 const e=t=>t.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
 const inline=t=>e(t).replace(/`([^`]+)`/g,'<code>$1</code>').replace(/\*\*([^*]+)\*\*|__([^_]+)__/g,(m,a,b)=>`<strong>${a||b}</strong>`).replace(/(^|[^*])\*([^*\s][^*]*)\*/g,'$1<em>$2</em>').replace(/(^|[^_\w])_([^_\s][^_]*)_/g,'$1<em>$2</em>').replace(/!\[([^\]]*)\]\(([^)\s]+)\)/g,'<img src="$2" alt="$1">').replace(/\[([^\]]+)\]\(([^)\s]+)\)/g,'<a href="$2">$1</a>');
 const lines=src.replace(/\r/g,'').split('\n');const out=[];let i=0;
 while(i<lines.length){
  const l=lines[i];
  if(/^```/.test(l)){const code=[];i++;while(i<lines.length&&!/^```/.test(lines[i]))code.push(lines[i++]);i++;out.push('<pre><code>'+e(code.join('\n'))+'</code></pre>');continue;}
  let m=l.match(/^(#{1,6})\s+(.*)$/);if(m){out.push(`<h${m[1].length}>${inline(m[2])}</h${m[1].length}>`);i++;continue;}
  if(/^\s*([-*_])\s*\1\s*\1[\s\1]*$/.test(l)){out.push('<hr>');i++;continue;}
  if(/^>\s?/.test(l)){const q=[];while(i<lines.length&&/^>\s?/.test(lines[i]))q.push(lines[i++].replace(/^>\s?/,''));out.push('<blockquote>'+inline(q.join(' '))+'</blockquote>');continue;}
  if(/^\s*[-*+]\s+/.test(l)){const it=[];while(i<lines.length&&/^\s*[-*+]\s+/.test(lines[i]))it.push('<li>'+inline(lines[i++].replace(/^\s*[-*+]\s+/,''))+'</li>');out.push('<ul>'+it.join('')+'</ul>');continue;}
  if(/^\s*\d+[.)]\s+/.test(l)){const it=[];while(i<lines.length&&/^\s*\d+[.)]\s+/.test(lines[i]))it.push('<li>'+inline(lines[i++].replace(/^\s*\d+[.)]\s+/,''))+'</li>');out.push('<ol>'+it.join('')+'</ol>');continue;}
  if(!l.trim()){i++;continue;}
  const p=[];while(i<lines.length&&lines[i].trim()&&!/^(#{1,6}\s|```|>|\s*[-*+]\s|\s*\d+[.)]\s)/.test(lines[i]))p.push(lines[i++]);
  out.push('<p>'+inline(p.join(' '))+'</p>');
 }
 return out.join('\n');
}
function aqCron(s){
 const f=s.trim().split(/\s+/);
 if(f.length!==5)return 'Escribe 5 campos separados por espacios: minuto hora día-del-mes mes día-de-la-semana.\nEjemplo: 0 9 * * 1-5';
 const [mi,ho,dm,mo,dw]=f;
 const MES=['','enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'];
 const DIA=['domingo','lunes','martes','miércoles','jueves','viernes','sábado','domingo'];
 const part=(v,unit,names)=>{
  if(v==='*')return null;
  let m=v.match(/^\*\/(\d+)$/);if(m)return `cada ${m[1]} ${unit}`;
  return v.split(',').map(x=>{const r=x.match(/^(\d+)-(\d+)(?:\/(\d+))?$/);const n=y=>names?(names[+y]||y):y;if(r)return `de ${n(r[1])} a ${n(r[2])}`+(r[3]?` cada ${r[3]}`:'');return n(x)}).join(', ');
 };
 const pad=x=>String(x).padStart(2,'0');
 let when;
 if(/^\d+$/.test(mi)&&/^\d+$/.test(ho))when=`a las ${pad(ho)}:${pad(mi)}`;
 else{const a=mi==='*'?'cada minuto':(/^\*\//.test(mi)?part(mi,'minutos'):`en el minuto ${part(mi,'')}`+(ho==='*'?' de cada hora':''));const b=ho==='*'?'':(/^\*\//.test(ho)?`, ${part(ho,'horas')}`:`, durante la hora ${part(ho,'')}`);when=a+b;}
 const ex=[];
 if(dm!=='*')ex.push(`el día ${part(dm,'días')} del mes`);
 if(mo!=='*')ex.push(`en ${part(mo,'meses',MES)}`);
 if(dw!=='*')ex.push(`si es ${part(dw,'días',DIA)}`);
 if(dm!=='*'&&dw!=='*')ex.push('(cron ejecuta la tarea si se cumple cualquiera de las dos condiciones de día)');
 return `Expresión: ${mi} ${ho} ${dm} ${mo} ${dw}\nSignificado: se ejecuta ${when}${ex.length?' '+ex.join(' '):', todos los días'}.\n\nCampos: minuto (0-59) · hora (0-23) · día del mes (1-31) · mes (1-12) · día de la semana (0-6, 0 = domingo)`;
}
const AQ_WORDS='abeja abrigo aceite agua águila ajedrez alfombra almendra ancla anillo antena árbol arco arena armario arroz atlas avena avión azúcar balcón ballena banco barco barro bosque botella brújula bufanda burbuja caballo cable cactus café caja calcetín cámara camino campana canción canguro carbón carpeta carta casco castillo cebolla cereza cielo cine círculo ciudad clavo cohete collar cometa concha corcho cuaderno cuerda cueva delfín desierto diamante dibujo dragón duna eco elefante espejo esponja estrella faro flauta foca fresa fuego galaxia galleta gato girasol globo gorila granja grillo guitarra helado hielo hierba hoja horno huevo iglú imán isla jardín jirafa jugo koala ladrillo lago lámpara lápiz laurel leche león libro limón llave lluvia lobo luna madera maleta mango manta mapa mar martillo medusa melón mesa miel molino montaña mosaico motor museo naranja nave niebla nube nuez océano oliva onda oreja oso oveja pájaro palmera pan panda papel paraguas pato peine pera perla pez piano piedra pimienta pingüino pino pirámide pizarra planeta playa pluma polvo puente puerta pulpo queso radio rana rayo red reloj río roble robot roca rosa rueda sal salmón sandía selva semilla seta silla sirena sofá sol sombrero submarino tambor taza teclado tejado telar tigre tijera tinta toalla tomate tormenta tornillo tortuga trébol tren trigo trompeta tulipán túnel uva vaso vela ventana verano viento violín volcán yate yogur zanahoria zapato zorro'.split(' ');
function aqPassphrase(n){
 n=Math.max(3,Math.min(10,parseInt(n,10)||5));
 const a=new Uint32Array(n);crypto.getRandomValues(a);
 const words=Array.from(a,x=>AQ_WORDS[x%AQ_WORDS.length]);
 const bits=(n*Math.log2(AQ_WORDS.length)).toFixed(0);
 return `${words.join('-')}\n\nPalabras: ${n} · Lista de ${AQ_WORDS.length} palabras · Entropía ≈ ${bits} bits`;
}
function aqParseHex(t){
 let m=String(t||'').trim().match(/^#?([0-9a-f]{3}|[0-9a-f]{6})$/i);if(!m)return null;
 let h=m[1];if(h.length===3)h=h.split('').map(c=>c+c).join('');
 return [0,2,4].map(i=>parseInt(h.slice(i,i+2),16));
}
function aqHsl([r,g,b]){
 r/=255;g/=255;b/=255;const mx=Math.max(r,g,b),mn=Math.min(r,g,b);let h=0,s=0;const l=(mx+mn)/2;
 if(mx!==mn){const d=mx-mn;s=l>.5?d/(2-mx-mn):d/(mx+mn);h=mx===r?(g-b)/d+(g<b?6:0):mx===g?(b-r)/d+2:(r-g)/d+4;h*=60;}
 return [Math.round(h),Math.round(s*100),Math.round(l*100)];
}
function aqFromHsl(h,s,l){
 h=((h%360)+360)%360;s/=100;l/=100;const k=n=>(n+h/30)%12,a=s*Math.min(l,1-l);
 const f=n=>Math.round(255*(l-a*Math.max(-1,Math.min(k(n)-3,9-k(n),1))));
 return '#'+[f(0),f(8),f(4)].map(x=>x.toString(16).padStart(2,'0')).join('');
}
function aqColor(s){
 const rgb=aqParseHex(s);let hexv;
 if(rgb)hexv='#'+rgb.map(x=>x.toString(16).padStart(2,'0')).join('');else hexv=hex();
 const c=aqParseHex(hexv),[h,sa,l]=aqHsl(c);
 return `${rgb?'':'Color aleatorio\n'}HEX: ${hexv}\nRGB: rgb(${c.join(', ')})\nHSL: hsl(${h}, ${sa}%, ${l}%)`;
}
function aqPalette(s){
 const base=aqParseHex(s)||aqParseHex(hex());const [h,sa,l]=aqHsl(base);const S=Math.max(35,sa);
 const pal=[['Base','#'+base.map(x=>x.toString(16).padStart(2,'0')).join('')],['Análogo −30°',aqFromHsl(h-30,S,l)],['Análogo +30°',aqFromHsl(h+30,S,l)],['Complementario',aqFromHsl(h+180,S,l)],['Claro',aqFromHsl(h,S,Math.min(92,l+30))],['Oscuro',aqFromHsl(h,S,Math.max(10,l-25))]];
 return pal.map(([n,c])=>`${c}  ${n}`).join('\n');
}
function aqGradient(s){
 const cs=(String(s).match(/#?[0-9a-f]{6}\b|#[0-9a-f]{3}\b/gi)||[]).map(x=>x.startsWith('#')?x:'#'+x);
 const a=cs[0]||hex(),b=cs[1]||hex();
 return `background: linear-gradient(135deg, ${a}, ${b});`;
}
function aqFormatCss(s){
 const t=s.replace(/\/\*[\s\S]*?\*\//g,'').replace(/\s+/g,' ').trim();
 let out='',ind=0,buf='';
 const decl=d=>d.trim().replace(/^([\w-]+)\s*:\s*/,'$1: ');
 const push=line=>{line=line.trim();if(line)out+='  '.repeat(ind)+line+'\n';};
 for(const c of t){
  if(c==='{'){push(buf.trim()+' {');buf='';ind++;}
  else if(c==='}'){if(buf.trim())push(decl(buf)+';');buf='';ind=Math.max(0,ind-1);push('}');if(ind===0)out+='\n';}
  else if(c===';'){push(decl(buf)+';');buf='';}
  else buf+=c;
 }
 if(buf.trim())push(buf);
 return out.trim();
}
function aqFormatHtml(s){
 const VOID=/^(area|base|br|col|embed|hr|img|input|link|meta|source|track|wbr|!doctype)$/i;
 const toks=s.replace(/>\s+</g,'><').trim().split(/(<[^>]+>)/).filter(x=>x.trim());
 let ind=0;const out=[];
 for(const t of toks){
  if(/^<\//.test(t)){ind=Math.max(0,ind-1);out.push('  '.repeat(ind)+t);}
  else if(/^<!--/.test(t)){out.push('  '.repeat(ind)+t);}
  else if(/^</.test(t)){out.push('  '.repeat(ind)+t);const name=(t.match(/^<\s*([!\w-]+)/)||[])[1]||'';if(!VOID.test(name)&&!/\/>$/.test(t))ind++;}
  else out.push('  '.repeat(ind)+t.trim());
 }
 return out.join('\n');
}
function aqJsonRead(s){
 const data=JSON.parse(s);const out=[];
 const walk=(v,p)=>{
  if(Array.isArray(v)){if(!v.length)out.push(`${p||'(raíz)'}: []`);v.forEach((x,i)=>walk(x,`${p}[${i}]`));}
  else if(v&&typeof v==='object'){const k=Object.keys(v);if(!k.length)out.push(`${p||'(raíz)'}: {}`);k.forEach(key=>walk(v[key],p?`${p}.${key}`:key));}
  else out.push(`${p||'(raíz)'}: ${v===null?'null':typeof v==='string'?v:String(v)}`);
 };
 walk(data,'');return out.join('\n');
}
const AQ_REGEX={
 email:['^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$','Correo electrónico con formato usuario@dominio.ext'],
 telefono:['^(\\+34\\s?)?[6789]\\d{2}\\s?\\d{3}\\s?\\d{3}$','Teléfono español de 9 cifras, con +34 opcional'],
 dni:['^[0-9]{8}[A-Za-z]$','DNI: 8 cifras y una letra (no comprueba la letra de control)'],
 nie:['^[XYZxyz][0-9]{7}[A-Za-z]$','NIE: X, Y o Z, 7 cifras y una letra'],
 cp:['^(0[1-9]|[1-4][0-9]|5[0-2])[0-9]{3}$','Código postal español (01000–52999)'],
 url:['^https?:\\/\\/[^\\s/$.?#].[^\\s]*$','URL que empieza por http:// o https://'],
 fecha:['^\\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\\d|3[01])$','Fecha ISO AAAA-MM-DD'],
 hora:['^([01]\\d|2[0-3]):[0-5]\\d$','Hora HH:MM en formato 24 h'],
 ipv4:['^((25[0-5]|2[0-4]\\d|1?\\d?\\d)\\.){3}(25[0-5]|2[0-4]\\d|1?\\d?\\d)$','Dirección IPv4 con octetos de 0 a 255'],
 hex:['^#?([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$','Color hexadecimal de 3 o 6 dígitos'],
 numero:['^-?\\d+(?:[.,]\\d+)?$','Número entero o decimal, con punto o coma'],
 palabra:['^[A-Za-zÁÉÍÓÚÜáéíóúüÑñ]+$','Una sola palabra con letras del español'],
 iban:['^ES\\d{22}$','IBAN español sin espacios (ES + 22 cifras)'],
 matricula:['^\\d{4}\\s?[BCDFGHJKLMNPRSTVWXYZ]{3}$','Matrícula española actual (1234 BCD)']
};
function aqRegexGen(s){
 const k=s.trim().toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
 const x=AQ_REGEX[k];
 if(!x)return 'Tipos disponibles: '+Object.keys(AQ_REGEX).join(', ');
 return `${x[1]}\n\nPatrón:\n${x[0]}\n\nEn JavaScript:\nconst re = /${x[0]}/;\n\nEn HTML (atributo pattern, sin ^ ni $):\n${x[0].replace(/^\^/,'').replace(/\$$/,'')}`;
}
const AQ_HTTP={100:['Continue','El servidor ha recibido las cabeceras y el cliente puede enviar el cuerpo.'],101:['Switching Protocols','Cambio de protocolo, por ejemplo a WebSocket.'],200:['OK','La petición se ha completado correctamente.'],201:['Created','Se ha creado un recurso nuevo (típico tras un POST).'],202:['Accepted','La petición se ha aceptado, pero se procesará más tarde.'],204:['No Content','Correcto, pero sin contenido en la respuesta.'],206:['Partial Content','Se devuelve solo una parte (descargas por rangos, vídeo).'],301:['Moved Permanently','El recurso se ha movido de forma permanente. Es la redirección recomendada para SEO.'],302:['Found','Redirección temporal.'],303:['See Other','Redirige a otra URL con GET, por ejemplo tras enviar un formulario.'],304:['Not Modified','El recurso no ha cambiado: el navegador usa su copia en caché.'],307:['Temporary Redirect','Redirección temporal que conserva el método HTTP.'],308:['Permanent Redirect','Redirección permanente que conserva el método HTTP.'],400:['Bad Request','La petición está mal formada (parámetros o JSON incorrectos).'],401:['Unauthorized','Falta autenticación o las credenciales no son válidas.'],403:['Forbidden','Estás identificado, pero no tienes permiso para ese recurso.'],404:['Not Found','El recurso no existe en esa URL.'],405:['Method Not Allowed','El método (GET, POST…) no está permitido en esa ruta.'],408:['Request Timeout','El cliente tardó demasiado en enviar la petición.'],409:['Conflict','Conflicto con el estado actual del recurso.'],410:['Gone','El recurso se eliminó de forma definitiva.'],413:['Content Too Large','El cuerpo de la petición es demasiado grande.'],415:['Unsupported Media Type','El formato enviado no se admite (revisa Content-Type).'],418:["I'm a teapot",'Código de broma del RFC 2324.'],422:['Unprocessable Content','La sintaxis es correcta, pero los datos no son válidos.'],429:['Too Many Requests','Se ha superado el límite de peticiones. Espera antes de reintentar.'],500:['Internal Server Error','Error genérico del servidor.'],501:['Not Implemented','El servidor no admite la función solicitada.'],502:['Bad Gateway','Un servidor intermedio recibió una respuesta no válida.'],503:['Service Unavailable','Servidor saturado o en mantenimiento.'],504:['Gateway Timeout','Un servidor intermedio no recibió respuesta a tiempo.']};
function aqHttp(s){
 const n=parseInt(s.trim(),10);const cat={1:'Informativo',2:'Éxito',3:'Redirección',4:'Error del cliente',5:'Error del servidor'}[Math.floor(n/100)];
 if(!cat)return 'Introduce un código entre 100 y 599, por ejemplo 404.';
 const x=AQ_HTTP[n];
 return x?`${n} ${x[0]}\nCategoría: ${n.toString()[0]}xx · ${cat}\n\n${x[1]}`:`${n}: código poco habitual.\nCategoría: ${n.toString()[0]}xx · ${cat}`;
}
