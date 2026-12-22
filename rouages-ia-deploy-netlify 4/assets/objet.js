/* Rouages IA : la forme de l'accueil.
   Un disque d'anneaux gris, ombrés au grain, coupé en deux. Les deux moitiés glissent l'une contre l'autre,
   se décalent puis se réalignent, et une petite boule rouge roule le long de la coupe.
   WebGL sans librairie. Sans WebGL : image fixe. Moins d'animations demandé : une seule image. */
(function(){
  var box = document.querySelector('.objet');
  if (!box) return;
  function fixe(){ box.classList.add('fixe'); }
  var cv = document.createElement('canvas');
  cv.setAttribute('aria-hidden', 'true');
  var gl = cv.getContext('webgl', {alpha:true, antialias:false, premultipliedAlpha:true});
  if (!gl) { fixe(); return; }

  var FS = [
  '#ifdef GL_FRAGMENT_PRECISION_HIGH',
  'precision highp float;',
  '#else',
  'precision mediump float;',
  '#endif',
  'uniform vec2 c;uniform float R,k,ang,glisse,boule;',
  'const float PI=3.14159265;',
  'float h(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}',
  'void main(){',
  '  vec2 p=(gl_FragCoord.xy-c)/R;float px=1.2/R;',
  /* le grain : des points d'encre, un peu plus gros qu'un pixel */
  '  float g=h(floor(gl_FragCoord.xy/max(1.,k*.8)));',
  '  float s=sin(ang),o=cos(ang);p=mat2(o,-s,s,o)*p;',
  '  float cote=p.x<0.?-1.:1.;',
  '  vec2 q=vec2(p.x,p.y-cote*glisse);float r=length(q);',
  '  float n=4.,i=min(floor(r*n),n-1.);',
  /* chaque demi-anneau passe du noir au clair, dans un sens puis dans l'autre */
  '  float v=atan(q.y,abs(q.x))/PI+.5;',
  '  if(mod(i+(cote>0.?1.:0.),2.)>.5)v=1.-v;',
  '  float ton=.035+.80*pow(smoothstep(.04,1.,v),1.55);',
  /* une ombre douce au bord intérieur de chaque anneau */
  '  ton*=.62+.38*smoothstep(0.,.55,fract(r*n));',
  '  ton*=.70+.30*smoothstep(0.,.16,abs(p.x));',
  '  ton+=(g-.5)*(.05+.62*ton*(1.-ton));',
  '  vec3 col=mix(vec3(.043,.043,.047),vec3(.953,.945,.925),clamp(ton,0.,1.));',
  '  float a=1.-smoothstep(1.-px,1.+px,r);',
  /* le trait de construction */
  '  float l=(1.-smoothstep(px*.45,px*1.1,abs(p.x)))*(1.-smoothstep(1.16,1.34,abs(p.y)))*.5;',
  '  col=mix(col,vec3(.75,.74,.72),l*(1.-a));a=max(a,l);',
  /* la boule rouge et son ombre */
  '  vec2 b=p-vec2(0.,boule);float d=length(b),rb=.125;',
  '  col*=1.-.55*(1.-smoothstep(rb,rb*2.1,length(b-vec2(.03,-.03))))*a;',
  '  float lum=.62+.5*smoothstep(-rb*1.1,rb*1.1,b.y*o-b.x*s+(b.x*o+b.y*s)*-.6)+(g-.5)*.34;',
  '  float m=1.-smoothstep(rb-px,rb+px,d);',
  '  col=mix(col,vec3(.90,.27,.22)*lum,m);a=max(a,m);',
  '  gl_FragColor=vec4(clamp(col,0.,1.)*a,a);',
  '}'].join('\n');
  function sh(type, src){ var s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); return s; }
  var pr = gl.createProgram();
  gl.attachShader(pr, sh(gl.VERTEX_SHADER, 'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}'));
  gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS));
  gl.linkProgram(pr);
  if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) { fixe(); return; }
  gl.useProgram(pr);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1,-1,3,-1,-1,3]), gl.STATIC_DRAW);
  var loc = gl.getAttribLocation(pr, 'a');
  gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
  var U = {}; ['c','R','k','ang','glisse','boule'].forEach(function(n){ U[n] = gl.getUniformLocation(pr, n); });

  var w, h, k, R, x, y;
  function size(){
    w = box.clientWidth; h = box.clientHeight; k = Math.min(Math.max(window.devicePixelRatio || 1, 1.5), 2);
    cv.width = Math.round(w * k); cv.height = Math.round(h * k); gl.viewport(0, 0, cv.width, cv.height);
    var foot = document.querySelector('.hero-foot'), haut = foot ? foot.offsetTop : h * .8;
    if (w > 760) {
      /* même axe que la phrase */
      R = Math.min((h - 76) * .37, w * .2); x = w - R * 1.12 - w * .07; y = foot ? haut + foot.offsetHeight / 2 : h / 2;
    } else {
      R = Math.min((haut - 120) * .40, w * .36); x = w / 2; y = 84 + (haut - 120) / 2;
    }
  }
  function ease(v){ v = v < 0 ? 0 : v > 1 ? 1 : v; return v < .5 ? 4 * v * v * v : 1 - Math.pow(-2 * v + 2, 3) / 2; }
  /* aligné, décalé d'un anneau, aligné, décalé dans l'autre sens */
  var CRANS = [0, .125, 0, -.125], BOULES = [0, .5, 0, -.5];
  function draw(t){
    var u = t / 1.6, i = Math.floor(u), e = ease((u - i - .25) / .75), a = i % 4, b = (i + 1) % 4;
    gl.uniform2f(U.c, x * k, (h - y) * k); gl.uniform1f(U.R, R * k); gl.uniform1f(U.k, k);
    gl.uniform1f(U.ang, .5 + t * .13);
    gl.uniform1f(U.glisse, CRANS[a] + (CRANS[b] - CRANS[a]) * e);
    gl.uniform1f(U.boule, BOULES[a] + (BOULES[b] - BOULES[a]) * e);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  }

  size(); box.appendChild(cv);
  var arret = window.matchMedia('(prefers-reduced-motion: reduce)').matches, T0 = 1.7;
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(function(){ size(); if (arret) draw(T0); });
  if (arret) { draw(T0); window.addEventListener('resize', function(){ size(); draw(T0); }); return; }
  var seen = true, raf = 0, last = 0, t = T0;
  function loop(ms){
    raf = 0; if (last) t += Math.min(.05, (ms - last) / 1000); last = ms; draw(t);
    if (seen && !document.hidden) raf = requestAnimationFrame(loop); else last = 0;
  }
  function go(){ if (!raf) raf = requestAnimationFrame(loop); }
  window.addEventListener('resize', size);
  if ('IntersectionObserver' in window) new IntersectionObserver(function(e){ seen = e[0].isIntersecting; if (seen) go(); }).observe(box);
  document.addEventListener('visibilitychange', go);
  go();
})();
