/* Rouages IA : l'objet de l'accueil.
   Une sculpture noire et liquide, coupée en tranches qui glissent comme un signal brouillé.
   Les coupes sont rouges. WebGL sans librairie, calculé dans le fragment shader.
   Sans WebGL : image fixe. Moins d'animations demandé : une seule image. */
(function(){
  var box = document.querySelector('.objet');
  if (!box) return;
  function fixe(){ box.classList.add('fixe'); }
  var cv = document.createElement('canvas');
  cv.setAttribute('aria-hidden', 'true');
  var gl = cv.getContext('webgl', {alpha:true, antialias:false, premultipliedAlpha:true, powerPreference:'high-performance'});
  if (!gl) { fixe(); return; }
  var hp = gl.getShaderPrecisionFormat(gl.FRAGMENT_SHADER, gl.HIGH_FLOAT);
  if (!hp || !hp.precision) { fixe(); return; }
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var small = window.innerWidth < 760;

  var FS = [
  'precision highp float;',
  'uniform vec2 res,off,turn;uniform float t,zoom;',
  'const float H=.17;',                                   /* épaisseur d'une tranche */
  'float h1(float n){return fract(sin(n*91.7)*43758.5453);}',
  'mat2 ro(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}',
  'float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}',
  /* la forme : un anneau tordu, avalé par des masses liquides */
  'float forme(vec3 p){',
  '  p.xz*=ro(turn.x);p.yz*=ro(turn.y);',
  '  vec3 q=p;q.x+=.16*sin(q.y*2.3+t*.45);q.z+=.14*sin(q.x*2.7-t*.35);',
  '  float a=atan(q.y,q.x);',
  '  float r=.30+.13*sin(a*2.+1.1+t*.3)+.06*sin(a*5.-t*.25);',
  '  vec2 c=vec2(length(q.xy*vec2(1.,.84))-.86,q.z+.26*sin(a*2.+.6));',
  '  float d=length(c)-r;',
  '  d=smin(d,length(p-vec3(-.80+.08*sin(t*.4),.62,.12))-.40,.42);',
  '  d=smin(d,length(p-vec3(.72,-.72+.08*cos(t*.5),-.10))-.44,.40);',
  '  d=smin(d,length((p-vec3(.10,-.05,.30+.1*sin(t*.37)))*vec3(1.,1.5,1.))-.20,.50);',
  '  d+=.018*sin(p.x*9.+t*.6)*sin(p.y*8.)*sin(p.z*9.-t*.4);',
  '  return d*.62;',
  '}',
  /* glissement d'une tranche : par à-coups, comme une image mal reçue */
  'float gl(float i){',
  '  float s=t*.42+h1(i)*3.,k=floor(s),f=smoothstep(0.,.16,fract(s));',
  '  float a=h1(i+k*7.3),b=h1(i+(k+1.)*7.3);',
  '  a=(a>.52)?(a-.76)*2.9:0.;b=(b>.52)?(b-.76)*2.9:0.;',
  '  return mix(a,b,f);',
  '}',
  'float tranche(vec3 p,float i,out float coupe){',
  '  float o=gl(i),e=mix(-.012,.012,step(.02,abs(o)));',
  '  float d=forme(p-vec3(o,0.,o*.25));',
  '  float s=abs(p.y-(i+.5)*H)-H*.5+e;',
  '  coupe=step(d,s);',
  '  return max(d,s);',
  '}',
  'float map(vec3 p,out float m){',
  '  float i=floor(p.y/H),n=(fract(p.y/H)>.5)?1.:-1.,c1,c2;',
  '  float a=tranche(p,i,c1),b=tranche(p,i+n,c2);',
  '  m=a<b?c1:c2;return min(a,b);',
  '}',
  /* studio : grandes boîtes de lumière craie, une rouge à droite */
  'float boite(vec3 r,vec3 n,vec3 u,vec2 s,float k){float d=dot(r,n);if(d<=0.)return 0.;vec3 v=cross(n,u);vec2 q=abs(vec2(dot(r,v),dot(r,u))/d)-s;return smoothstep(k,-k,max(q.x,q.y));}',
  'vec3 env(vec3 r){',
  '  vec3 craie=vec3(.953,.945,.925),rouge=vec3(.86,.16,.12);',
  '  vec3 c=craie*(.018+.05*smoothstep(-.2,1.,r.y));',
  '  c+=craie*1.25*boite(r,normalize(vec3(-.75,.75,.45)),normalize(vec3(.5,.7,-.3)),vec2(.34,.85),.10);',
  '  c+=craie*.75*boite(r,normalize(vec3(.35,.95,-.1)),vec3(1.,0.,0.),vec2(.10,1.1),.05);',
  '  c+=craie*.45*boite(r,normalize(vec3(-.95,-.25,.3)),vec3(0.,1.,0.),vec2(.07,1.3),.05);',
  '  c+=rouge*1.5*boite(r,normalize(vec3(.95,-.10,.18)),vec3(0.,1.,0.),vec2(.42,.9),.22);',
  '  c+=rouge*.35*boite(r,normalize(vec3(.2,-1.,.2)),vec3(1.,0.,0.),vec2(.8,.8),.5);',
  '  return c;',
  '}',
  'void main(){',
  '  vec2 uv=(gl_FragCoord.xy*2.-res)/res.y/zoom-off;',
  '  vec3 ro_=vec3(0.,0.,5.4),rd=normalize(vec3(uv,-2.55));',
  '  float b=dot(ro_,rd),c=dot(ro_,ro_)-4.;float D=b*b-c;',
  '  if(D<0.){gl_FragColor=vec4(0.);return;}',
  '  float z=-b-sqrt(D),end=-b+sqrt(D),m=0.,d=1.,px=1.4/res.y/zoom/2.55,cov=1e3;bool hit=false;',
  '  for(int i=0;i<84;i++){',
  '    d=map(ro_+rd*z,m);',
  '    if(d<px*z*.5){hit=true;break;}',
  '    cov=min(cov,d/(px*z));z+=d*.92;if(z>end)break;',
  '  }',
  '  if(!hit){float a=clamp(1.-cov*.7,0.,1.)*.5;gl_FragColor=vec4(vec3(.03)*a,a);return;}',
  '  vec3 p=ro_+rd*z;float mm;',
  '  vec2 e=vec2(1.,-1.)*.0014;',
  '  vec3 n=normalize(e.xyy*map(p+e.xyy,mm)+e.yyx*map(p+e.yyx,mm)+e.yxy*map(p+e.yxy,mm)+e.xxx*map(p+e.xxx,mm));',
  /* les tranches déplacées reflètent le studio en gros pixels */
  '  vec3 r=reflect(rd,n);float gi=gl(floor(p.y/H));',
  '  if(abs(gi)>.05&&m<.5){vec3 b3=(floor(r*6.)+.5)/6.;r=normalize(b3);}',
  '  float fr=pow(1.-max(dot(n,-rd),0.),4.);',
  '  float ao=clamp(map(p+n*.12,mm)/.07,0.,1.);ao=.4+.6*ao;',
  '  vec3 col=env(r)*(.42+.9*fr)*ao;',
  '  float dif=max(dot(n,normalize(vec3(-.6,.7,.5))),0.);col+=vec3(.05,.049,.047)*dif*dif;',
  /* coupes : rouge, avec un grain de pixels */
  '  if(m>.5&&abs(n.y)>.6){',
  '    vec2 g=floor(p.xz*26.);float k=h1(g.x*3.1+g.y*17.7+floor(t*3.)*.37);',
  '    float prof=clamp(-forme(p)*3.,0.,1.);',
  '    col=vec3(.86,.17,.13)*(.35+.55*prof+.55*step(.86,k))*(.5+.5*ao);',
  '  }',
  '  float gr=fract(sin(dot(gl_FragCoord.xy,vec2(12.98,78.23)))*43758.5)-.5;',
  '  col=col/(1.+col*.25);col=pow(max(col,0.),vec3(.80))+gr*.022;',
  '  gl_FragColor=vec4(max(col,0.),1.);',
  '}'].join('\n');

  function sh(type, src){ var s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) console.warn(gl.getShaderInfoLog(s)); return s; }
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
  var U = {}; ['res','off','turn','t','zoom'].forEach(function(n){ U[n] = gl.getUniformLocation(pr, n); });

  /* Le nombre de pixels calculés s'adapte à la vitesse de l'appareil */
  var budget = small ? 420000 : 2400000, w = 0, h = 0, mx = 0, my = 0, cx = 0, cy = 0;
  function size(){
    w = box.clientWidth; h = box.clientHeight;
    var k = Math.min(window.devicePixelRatio || 1, 2, Math.sqrt(budget / (w * h)));
    if (reduce) k = Math.min(window.devicePixelRatio || 1, 2);
    cv.width = Math.round(w * k); cv.height = Math.round(h * k);
    gl.viewport(0, 0, cv.width, cv.height);
  }
  function draw(ms){
    var t = ms / 1000 + 24, wide = w > h;
    cx += (mx - cx) * .05; cy += (my - cy) * .05;
    gl.uniform2f(U.res, cv.width, cv.height);
    gl.uniform1f(U.t, t);
    gl.uniform1f(U.zoom, wide ? Math.min(1.02, w / h * .72) : w / h * 1.12);
    gl.uniform2f(U.off, wide ? .34 : 0, wide ? .06 : .62);
    gl.uniform2f(U.turn, .5 + t * .10 + cx * .35, .35 + Math.sin(t * .13) * .35 + cy * .25);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  }
  size();
  box.appendChild(cv); box.classList.add('on');
  if (reduce) { draw(0); window.addEventListener('resize', function(){ size(); draw(0); }); return; }
  var seen = true, raf = 0, last = 0, lent = 0, n = 0;
  function loop(ms){
    raf = 0; draw(ms);
    if (last) { lent += ms - last; if (++n === 30) { if (lent / n > 26 && budget > 160000) { budget *= .62; size(); draw(ms); } lent = n = 0; } }
    last = ms;
    if (seen && !document.hidden) raf = requestAnimationFrame(loop); else { last = 0; lent = n = 0; }
  }
  function go(){ if (!raf) raf = requestAnimationFrame(loop); }
  window.addEventListener('resize', size);
  if ('IntersectionObserver' in window) new IntersectionObserver(function(e){ seen = e[0].isIntersecting; if (seen) go(); }).observe(box);
  document.addEventListener('visibilitychange', go);
  window.addEventListener('pointermove', function(e){ mx = e.clientX / window.innerWidth * 2 - 1; my = e.clientY / window.innerHeight * 2 - 1; }, {passive:true});
  go();
})();
