/* Rouages IA : le ruban tissé de l'accueil.
   Une bande sans fin, faite de milliers de petites perles, avec un seul fil de couleur.
   WebGL sans librairie. Sans WebGL, l'image fixe reste en place. Si l'utilisateur demande
   moins d'animations, une seule image est dessinée. */
(function(){
  var box = document.querySelector('.ruban');
  if (!box) return;
  var cv = document.createElement('canvas');
  cv.setAttribute('aria-hidden', 'true');
  var gl = cv.getContext('webgl', {alpha:true, antialias:true, premultipliedAlpha:true});
  if (!gl) { box.classList.add('fixe'); return; }
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var small = window.innerWidth < 760;
  var NU = small ? 640 : 860, NV = small ? 35 : 47;

  var VS = [
    'precision highp float;',
    'attribute vec2 a;',                       /* a.x : le long de la bande (0 à 1), a.y : en travers (-1 à 1) */
    'uniform float t,asp,px;uniform vec2 turn,off;uniform float zoom;',
    'varying vec3 c;varying float fil;',
    'const float P=6.2831853;',
    'float h(float n){return fract(sin(n*127.1)*43758.5453);}',
    'vec3 pos(float u,float v){',
    '  float w=u*P;',
    '  float R=1.36+.13*sin(w*2.+t*.35);',
    '  float tw=w*1.5+.5*sin(w+t*.28)+.6;',     /* demi-tours : le ruban n'a qu'une seule face */
    '  float b=.66*v;',
    '  float cu=.12*sin(v*2.6)*cos(w*3.+t*.5);',
    '  vec3 d=vec3(cos(w),sin(w),0.);',
    '  return d*(R+b*cos(tw)-cu*sin(tw))+vec3(0.,0.,b*sin(tw)+cu*cos(tw)+.20*sin(w*3.+t*.4));',
    '}',
    'void main(){',
    '  vec3 p=pos(a.x,a.y);',
    '  vec3 du=pos(a.x+.0015,a.y)-p,dv=pos(a.x,a.y+.02)-p;',
    '  vec3 n=normalize(cross(du,dv));',
    '  float i=floor(a.x*NU+.5),j=floor((a.y*.5+.5)*(NV-1.)+.5);',
    '  float over=mod(i+j,2.)*2.-1.;',          /* dessus, dessous : le tissage */
    '  p+=n*over*.009;',
    '  float cy=cos(turn.x),sy=sin(turn.x),cx=cos(turn.y),sx=sin(turn.y);',
    '  mat3 m=mat3(cy,0.,-sy,0.,1.,0.,sy,0.,cy)*mat3(1.,0.,0.,0.,cx,sx,0.,-sx,cx);',
    '  p=m*p;n=m*n;',
    '  if(n.z<0.)n=-n;',
    '  float z=6.2-p.z;',
    '  gl_Position=vec4((p.x*zoom/asp+off.x*z/6.2),p.y*zoom+off.y*z/6.2,(z-6.2)*.35*z/6.2,z)*vec4(1.);',
    /* bandes claires et foncées, comme le fond de la marque */
    '  float bu=h(floor(i/10.)),bv=h(floor(abs(j-(NV-1.)*.5)/4.)+7.);',
    '  float tone=.30+.55*step(.62,bu)+.45*step(.55,bv);',
    '  vec3 L=normalize(vec3(-.55,.75,.55));',
    '  float dif=max(dot(n,L),0.);',
    '  float rim=pow(1.-abs(n.z),3.);',
    '  float fog=smoothstep(8.1,4.7,z);',
    '  float lum=(.05+dif*dif*1.05+rim*.35)*tone*mix(.16,1.,fog);',
    '  fil=step(abs(j-(NV-1.)*.5),.5);',
    '  float pulse=.62+.38*sin(a.x*P*2.-t*1.1);',
    '  vec3 rouge=vec3(.95,.24,.20);',
    /* lumière rouge rasante, venue de la droite */
    '  float lr=pow(max(dot(n,normalize(vec3(.92,-.12,.22))),0.),2.2)*mix(.25,1.,fog);',
    '  c=mix(vec3(.953,.945,.925)*lum+rouge*lr*(.16+.34*tone),rouge*(.30+.85*dif+.25*rim)*mix(.35,1.,fog)*(.65+.5*pulse),fil);',
    '  gl_PointSize=px*zoom/z*(1.+.45*fil);',
    '}'].join('\n').replace(/\bNU\b/g, NU + '.').replace(/\bNV\b/g, NV + '.');
  var FS = [
    'precision mediump float;varying vec3 c;varying float fil;',
    'void main(){vec2 q=gl_PointCoord*2.-1.;float r=dot(q,q);if(r>1.)discard;',
    'float z=sqrt(1.-r);vec3 n=vec3(q.x,-q.y,z);',
    'float d=max(dot(n,normalize(vec3(-.5,.7,.6))),0.);',
    'float s=pow(max(dot(n,normalize(vec3(-.32,.5,.8))),0.),22.);',
    'vec3 o=c*(.22+.95*d)+c*s*.7;gl_FragColor=vec4(o,1.);}'].join('\n');

  function sh(type, src){ var s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); return s; }
  var pr = gl.createProgram();
  gl.attachShader(pr, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS));
  gl.linkProgram(pr);
  if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) { box.classList.add('fixe'); return; }
  gl.useProgram(pr);
  var A = new Float32Array(NU * NV * 2), k = 0;
  for (var i = 0; i < NU; i++) for (var j = 0; j < NV; j++) { A[k++] = i / NU; A[k++] = j / (NV - 1) * 2 - 1; }
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, A, gl.STATIC_DRAW);
  var loc = gl.getAttribLocation(pr, 'a');
  gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
  gl.enable(gl.DEPTH_TEST); gl.clearColor(0, 0, 0, 0);
  var U = {}; ['t','asp','px','turn','off','zoom'].forEach(function(n){ U[n] = gl.getUniformLocation(pr, n); });

  var w = 0, h = 0, mx = 0, my = 0, cx = 0, cy = 0;
  function size(){
    var dpr = Math.min(window.devicePixelRatio || 1, 2);
    w = box.clientWidth; h = box.clientHeight;
    cv.width = Math.round(w * dpr); cv.height = Math.round(h * dpr);
    gl.viewport(0, 0, cv.width, cv.height);
  }
  function draw(ms){
    var t = ms / 1000 + 4, wide = w > h;
    cx += (mx - cx) * .04; cy += (my - cy) * .04;
    var zoom = wide ? 3.35 : 2.9 * Math.min(1, w / h * 1.5);
    gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.uniform1f(U.t, t); gl.uniform1f(U.asp, w / h); gl.uniform1f(U.zoom, zoom);
    gl.uniform1f(U.px, cv.height * .0098 * (small ? 1.3 : 1));
    gl.uniform2f(U.turn, .55 + Math.sin(t * .11) * .3 + cx * .25, -.85 + Math.sin(t * .09) * .14 + cy * .18);
    gl.uniform2f(U.off, wide ? 1.0 : 0, wide ? .55 : 1.0);
    gl.drawArrays(gl.POINTS, 0, NU * NV);
  }
  size();
  box.appendChild(cv); box.classList.add('on');
  var seen = true, raf = 0;
  function loop(ms){ raf = 0; draw(ms); if (seen && !document.hidden) raf = requestAnimationFrame(loop); }
  function go(){ if (!raf) raf = requestAnimationFrame(loop); }
  window.addEventListener('resize', function(){ size(); draw(performance.now()); });
  if (reduce) { draw(3000); return; }
  if ('IntersectionObserver' in window) new IntersectionObserver(function(e){ seen = e[0].isIntersecting; if (seen) go(); }).observe(box);
  document.addEventListener('visibilitychange', go);
  window.addEventListener('pointermove', function(e){ mx = e.clientX / window.innerWidth * 2 - 1; my = e.clientY / window.innerHeight * 2 - 1; }, {passive:true});
  go();
})();
