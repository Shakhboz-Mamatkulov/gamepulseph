(function () {
  'use strict';

  // Edit this constant to change where the CTA button sends players.
  const CTA_DESTINATION_URL = window.GamePulsePaths ? window.GamePulsePaths.withPrefix('news.html') : 'news.html';

  const GAME_DURATION_MS = 6000;

  function initGame() {
    const frame = document.querySelector('.game-frame');
    if (!frame) return;
    const canvas = frame.querySelector('canvas');
    const startOverlay = frame.querySelector('.game-start-overlay');
    const resultOverlay = frame.querySelector('.game-result-overlay');
    const startBtn = frame.querySelector('.game-start-btn');
    const scoreEl = frame.querySelector('[data-score]');
    const timeEl = frame.querySelector('[data-time]');
    const finalScoreEl = document.querySelector('[data-final-score]');
    const ctx = canvas.getContext('2d');

    let dpr = window.devicePixelRatio || 1;
    let cw, ch;
    function resizeCanvas() {
      const rect = frame.getBoundingClientRect();
      cw = canvas.width = rect.width * dpr;
      ch = canvas.height = rect.height * dpr;
      canvas.style.width = rect.width + 'px';
      canvas.style.height = rect.height + 'px';
    }
    resizeCanvas();
    window.addEventListener('resize', resizeCanvas);

    let ship, stars, asteroids, running, startTime, rafId, score;
    const keys = {};

    function reset() {
      ship = { x: cw / 2, y: ch * 0.8, vx: 0, r: 14 * dpr };
      stars = [];
      asteroids = [];
      score = 0;
      running = false;
      for (let i = 0; i < 5; i++) spawnStar();
      for (let i = 0; i < 4; i++) spawnAsteroid();
    }

    function spawnStar() {
      stars.push({
        x: Math.random() * cw,
        y: -Math.random() * ch,
        r: 7 * dpr,
        speed: (1.2 + Math.random() * 1.2) * dpr,
        spin: Math.random() * Math.PI,
      });
    }
    function spawnAsteroid() {
      asteroids.push({
        x: Math.random() * cw,
        y: -Math.random() * ch - 40,
        r: (12 + Math.random() * 10) * dpr,
        speed: (1.5 + Math.random() * 1.8) * dpr,
        spin: Math.random() * Math.PI,
        rot: 0,
      });
    }

    function drawShip() {
      ctx.save();
      ctx.translate(ship.x, ship.y);
      const grad = ctx.createLinearGradient(-16 * dpr, 0, 16 * dpr, 0);
      grad.addColorStop(0, '#4d7fff');
      grad.addColorStop(1, '#33e7ff');
      ctx.fillStyle = grad;
      ctx.beginPath();
      ctx.moveTo(0, -18 * dpr);
      ctx.lineTo(13 * dpr, 16 * dpr);
      ctx.lineTo(0, 9 * dpr);
      ctx.lineTo(-13 * dpr, 16 * dpr);
      ctx.closePath();
      ctx.fill();
      ctx.fillStyle = 'rgba(0,255,163,0.85)';
      ctx.beginPath();
      ctx.ellipse(0, 18 * dpr, 5 * dpr, 9 * dpr, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.restore();
    }

    function drawStar(s) {
      ctx.save();
      ctx.translate(s.x, s.y);
      ctx.rotate(s.spin);
      ctx.fillStyle = '#ffd166';
      ctx.shadowColor = '#ffd166';
      ctx.shadowBlur = 12 * dpr;
      ctx.beginPath();
      for (let i = 0; i < 5; i++) {
        const a1 = (i * 2 * Math.PI) / 5 - Math.PI / 2;
        const a2 = a1 + Math.PI / 5;
        ctx.lineTo(Math.cos(a1) * s.r, Math.sin(a1) * s.r);
        ctx.lineTo(Math.cos(a2) * s.r * 0.45, Math.sin(a2) * s.r * 0.45);
      }
      ctx.closePath();
      ctx.fill();
      ctx.restore();
    }

    function drawAsteroid(a) {
      ctx.save();
      ctx.translate(a.x, a.y);
      ctx.rotate(a.rot);
      ctx.fillStyle = '#4a3b52';
      ctx.strokeStyle = '#9d4dff';
      ctx.lineWidth = 1.5 * dpr;
      ctx.beginPath();
      const points = 7;
      for (let i = 0; i < points; i++) {
        const ang = (i / points) * Math.PI * 2;
        const rr = a.r * (0.75 + 0.25 * Math.sin(i * 3 + a.spin));
        const px = Math.cos(ang) * rr;
        const py = Math.sin(ang) * rr;
        i === 0 ? ctx.moveTo(px, py) : ctx.lineTo(px, py);
      }
      ctx.closePath();
      ctx.fill();
      ctx.stroke();
      ctx.restore();
    }

    function dist(a, b) { return Math.hypot(a.x - b.x, a.y - b.y); }

    function step(ts) {
      if (!startTime) startTime = ts;
      const elapsed = ts - startTime;
      const remain = Math.max(0, GAME_DURATION_MS - elapsed);

      ctx.clearRect(0, 0, cw, ch);

      // background grid
      ctx.strokeStyle = 'rgba(77,127,255,0.06)';
      for (let gx = 0; gx < cw; gx += 30 * dpr) { ctx.beginPath(); ctx.moveTo(gx, 0); ctx.lineTo(gx, ch); ctx.stroke(); }

      // move ship with keys / pointer target
      const speed = 6 * dpr;
      if (keys.left) ship.x -= speed;
      if (keys.right) ship.x += speed;
      if (ship.targetX !== undefined) {
        ship.x += (ship.targetX - ship.x) * 0.18;
      }
      ship.x = Math.max(18 * dpr, Math.min(cw - 18 * dpr, ship.x));

      stars.forEach((s) => { s.y += s.speed; s.spin += 0.05; });
      asteroids.forEach((a) => { a.y += a.speed; a.rot += 0.03; });

      stars = stars.filter((s) => {
        if (dist(s, ship) < s.r + ship.r * 0.7) { score++; spawnStar(); return false; }
        if (s.y > ch + 20) { spawnStar(); return false; }
        return true;
      });
      asteroids = asteroids.filter((a) => {
        if (dist(a, ship) < a.r + ship.r * 0.6) { spawnAsteroid(); return false; }
        if (a.y > ch + 40) { spawnAsteroid(); return false; }
        return true;
      });

      stars.forEach(drawStar);
      asteroids.forEach(drawAsteroid);
      drawShip();

      if (scoreEl) scoreEl.textContent = score;
      if (timeEl) timeEl.textContent = (remain / 1000).toFixed(1) + 's';

      if (elapsed < GAME_DURATION_MS) {
        rafId = requestAnimationFrame(step);
      } else {
        endGame();
      }
    }

    function endGame() {
      running = false;
      cancelAnimationFrame(rafId);
      if (finalScoreEl) finalScoreEl.textContent = score;
      resultOverlay.style.display = 'flex';
      launchConfetti();
    }

    function startGame() {
      reset();
      startOverlay.style.display = 'none';
      resultOverlay.style.display = 'none';
      running = true;
      startTime = null;
      rafId = requestAnimationFrame(step);
    }

    startBtn && startBtn.addEventListener('click', startGame);

    document.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowLeft') keys.left = true;
      if (e.key === 'ArrowRight') keys.right = true;
    });
    document.addEventListener('keyup', (e) => {
      if (e.key === 'ArrowLeft') keys.left = false;
      if (e.key === 'ArrowRight') keys.right = false;
    });

    function pointerMove(clientX) {
      const rect = canvas.getBoundingClientRect();
      ship.targetX = (clientX - rect.left) * dpr;
    }
    canvas.addEventListener('mousemove', (e) => { if (running) pointerMove(e.clientX); });
    canvas.addEventListener('touchmove', (e) => {
      if (running && e.touches[0]) { pointerMove(e.touches[0].clientX); e.preventDefault(); }
    }, { passive: false });

    reset();

    const ctaBtn = document.querySelector('[data-game-cta]');
    if (ctaBtn) ctaBtn.setAttribute('href', CTA_DESTINATION_URL);

    const playAgainBtn = document.querySelector('[data-play-again]');
    if (playAgainBtn) playAgainBtn.addEventListener('click', startGame);
  }

  function launchConfetti() {
    const canvas = document.getElementById('confetti-canvas');
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
    const colors = ['#4d7fff', '#9d4dff', '#33e7ff', '#00ffa3', '#ffc24d'];
    const pieces = Array.from({ length: 140 }, () => ({
      x: Math.random() * canvas.width,
      y: -20 - Math.random() * canvas.height * 0.3,
      w: 6 + Math.random() * 6,
      h: 10 + Math.random() * 6,
      vy: 2 + Math.random() * 3,
      vx: (Math.random() - 0.5) * 2,
      rot: Math.random() * Math.PI,
      vr: (Math.random() - 0.5) * 0.2,
      color: colors[Math.floor(Math.random() * colors.length)],
    }));
    let frame = 0;
    const maxFrames = 200;
    function tick() {
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      pieces.forEach((p) => {
        p.x += p.vx; p.y += p.vy; p.rot += p.vr;
        ctx.save();
        ctx.translate(p.x, p.y);
        ctx.rotate(p.rot);
        ctx.fillStyle = p.color;
        ctx.fillRect(-p.w / 2, -p.h / 2, p.w, p.h);
        ctx.restore();
      });
      frame++;
      if (frame < maxFrames) requestAnimationFrame(tick);
      else ctx.clearRect(0, 0, canvas.width, canvas.height);
    }
    requestAnimationFrame(tick);
  }

  document.addEventListener('DOMContentLoaded', initGame);
})();
