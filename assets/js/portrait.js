/* A progressive enhancement of the real portrait. The image remains the
   accessible, no-JS, reduced-motion, and unsupported-browser fallback. */
(() => {
  const figure = document.querySelector('[data-portrait]');
  if (!figure) return;
  const art = figure.querySelector('.portrait-art');
  const image = art.querySelector('img');
  const replay = figure.querySelector('.portrait-replay');
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  let cleanup = () => {};

  function start() {
    cleanup();
    if (reduced.matches || !image.complete || !image.naturalWidth) return;
    const canvas = document.createElement('canvas');
    canvas.setAttribute('aria-hidden', 'true');
    const gl = canvas.getContext('webgl', { alpha: false, antialias: false, depth: false, powerPreference: 'low-power' });
    if (!gl) return;

    const vertex = `
      attribute vec2 position;
      varying vec2 uv;
      void main() { uv = position * .5 + .5; gl_Position = vec4(position, 0., 1.); }
    `;
    const fragment = `
      precision mediump float;
      varying vec2 uv;
      uniform sampler2D portrait;
      uniform float progress;
      uniform float time;
      uniform float energy;
      uniform float aspect;
      uniform vec2 pointer;
      float random(vec2 p) { return fract(sin(dot(p, vec2(12.9898,78.233))) * 43758.5453); }
      void main() {
        vec3 ground = vec3(.0235294, .309804, .274510);
        vec2 delta = (uv - pointer) * vec2(aspect, 1.);
        float distance = length(delta);
        float field = exp(-distance * distance * 18.);
        float ripple = sin(distance * 62. - time * 10.) * field * energy;
        vec2 shift = normalize(delta + vec2(.0001)) * (ripple * .055 + field * energy * .035);
        float row = floor(uv.y * 110.);
        float arrival = 1. - smoothstep(.05, .95, progress);
        float column = floor(uv.x * 80.);
        shift.x += sin(row * 1.7 + time * 2.) * arrival * .19;
        shift.y += cos(column * 2.3 + time * 1.5) * arrival * .10;
        shift.x += sin(row * 2.4 + time * 7.) * field * energy * .022;
        vec3 color = max(texture2D(portrait, clamp(uv + shift, .001, .999)).rgb, ground);
        vec2 cell = floor(uv * vec2(90., 120.));
        float threshold = random(cell) * .38 + (1. - uv.y) * .25;
        float assembled = smoothstep(threshold, threshold + .28, progress);
        color = mix(ground, color, .20 + .80 * assembled);
        float ink = clamp((dot(color, vec3(.299,.587,.114)) - .27) * 2., 0., 1.);
        color += vec3(.26,.18,.34) * ripple * ink;
        gl_FragColor = vec4(color, 1.);
      }
    `;
    const resources = [];
    function shader(type, source) {
      const result = gl.createShader(type);
      resources.push(() => gl.deleteShader(result));
      gl.shaderSource(result, source);
      gl.compileShader(result);
      if (!gl.getShaderParameter(result, gl.COMPILE_STATUS)) throw new Error('Portrait shader unavailable');
      return result;
    }

    let frame = 0;
    let visible = true;
    let disposed = false;
    let introStart = performance.now();
    let lastTime = introStart;
    let intensity = 0;
    const pointer = [.5, .5];
    let resizeObserver;
    let observer;
    let program;

    function stop() {
      if (disposed) return;
      disposed = true;
      cancelAnimationFrame(frame);
      resizeObserver?.disconnect();
      observer?.disconnect();
      art.removeEventListener('pointermove', move);
      replay.removeEventListener('click', restart);
      document.removeEventListener('visibilitychange', visibility);
      canvas.removeEventListener('webglcontextlost', lost);
      resources.reverse().forEach(release => release());
      canvas.remove();
      art.classList.remove('portrait-ready');
      replay.hidden = true;
    }
    cleanup = stop;

    function schedule() {
      if (!frame && !disposed && visible && !document.hidden) frame = requestAnimationFrame(render);
    }
    function move(event) {
      if (event.pointerType === 'touch') return;
      const bounds = art.getBoundingClientRect();
      pointer[0] = (event.clientX - bounds.left) / bounds.width;
      pointer[1] = 1 - (event.clientY - bounds.top) / bounds.height;
      intensity = 1;
      schedule();
    }
    function restart() {
      introStart = performance.now();
      intensity = 0;
      schedule();
    }
    function visibility() { if (!document.hidden) schedule(); }
    function lost(event) { event.preventDefault(); stop(); }

    try {
      program = gl.createProgram();
      resources.push(() => gl.deleteProgram(program));
      gl.attachShader(program, shader(gl.VERTEX_SHADER, vertex));
      gl.attachShader(program, shader(gl.FRAGMENT_SHADER, fragment));
      gl.linkProgram(program);
      if (!gl.getProgramParameter(program, gl.LINK_STATUS)) throw new Error('Portrait renderer unavailable');
      gl.useProgram(program);
      const buffer = gl.createBuffer();
      resources.push(() => gl.deleteBuffer(buffer));
      gl.bindBuffer(gl.ARRAY_BUFFER, buffer);
      gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1,-1, 1,-1, -1,1, -1,1, 1,-1, 1,1]), gl.STATIC_DRAW);
      const position = gl.getAttribLocation(program, 'position');
      gl.enableVertexAttribArray(position);
      gl.vertexAttribPointer(position, 2, gl.FLOAT, false, 0, 0);
      const texture = gl.createTexture();
      resources.push(() => gl.deleteTexture(texture));
      gl.bindTexture(gl.TEXTURE_2D, texture);
      gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, true);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, image);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
      const uniforms = Object.fromEntries(['progress','time','energy','aspect','pointer'].map(name => [name, gl.getUniformLocation(program, name)]));

      function resize() {
        const bounds = art.getBoundingClientRect();
        const scale = Math.min(window.devicePixelRatio || 1, 2);
        canvas.width = Math.max(1, Math.round(bounds.width * scale));
        canvas.height = Math.max(1, Math.round(bounds.height * scale));
        gl.viewport(0, 0, canvas.width, canvas.height);
        schedule();
      }
      render = function(now) {
        frame = 0;
        if (disposed || !visible || document.hidden) return;
        const elapsed = Math.min(now - lastTime, 50);
        lastTime = now;
        const progress = Math.min((now - introStart) / 2400, 1);
        intensity *= Math.pow(.94, elapsed / 16.67);
        if (intensity < .005) intensity = 0;
        gl.uniform1f(uniforms.progress, progress);
        gl.uniform1f(uniforms.time, now / 1000);
        gl.uniform1f(uniforms.energy, intensity);
        gl.uniform1f(uniforms.aspect, canvas.width / canvas.height);
        gl.uniform2f(uniforms.pointer, ...pointer);
        gl.drawArrays(gl.TRIANGLES, 0, 6);
        if (progress < 1 || intensity > 0) schedule();
      };
      art.append(canvas);
      resize();
      art.classList.add('portrait-ready');
      replay.hidden = false;
      art.addEventListener('pointermove', move, { passive: true });
      replay.addEventListener('click', restart);
      canvas.addEventListener('webglcontextlost', lost);
      document.addEventListener('visibilitychange', visibility);
      resizeObserver = new ResizeObserver(resize);
      resizeObserver.observe(art);
      observer = new IntersectionObserver(entries => {
        visible = entries[0].isIntersecting;
        if (visible) schedule();
      });
      observer.observe(art);
    } catch (_) {
      stop();
    }
    function render() {}
  }
  image.addEventListener('load', start, { once: true });
  reduced.addEventListener('change', start);
  start();
})();
