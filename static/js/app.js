// App JS: vanilla interactions, animations, and WebSocket hooks

document.addEventListener('DOMContentLoaded', function () {
  initGlobalSidebar();
  initFocusMode();
  initSplash();
  initAutoTimer();
  updateUIFocusDisplays();
  initSignOut();
});

let productivitySeconds = parseInt(localStorage.getItem('ws_focus_seconds') || "0");
let isTrackingActive = localStorage.getItem('ws_tracking_on') !== 'false';

function initAutoTimer() {
  setInterval(() => {
    if (isTrackingActive && !document.hidden) {
      productivitySeconds++;
      if (productivitySeconds % 5 === 0) {
        localStorage.setItem('ws_focus_seconds', productivitySeconds);
        updateUIFocusDisplays();
      }
    }
  }, 1000);
}

function updateUIFocusDisplays() {
  const statVal = document.getElementById('statFocus');
  const dashVal = document.getElementById('pomodoroTimer');
  const hrs = (productivitySeconds / 3600).toFixed(1);
  const m = Math.floor(productivitySeconds / 60);
  const s = productivitySeconds % 60;
  const timeStr = `${String(Math.floor(m / 60)).padStart(2, '0')}:${String(m % 60).padStart(2, '0')}:${String(s).padStart(2, '0')}`;

  if (statVal) statVal.textContent = hrs + 'h';
  if (dashVal) dashVal.textContent = timeStr;
}

window.setTracking = function (state) {
  isTrackingActive = state;
  localStorage.setItem('ws_tracking_on', state);
  const startBtn = document.getElementById('pomStart');
  const pauseBtn = document.getElementById('pomPause');
  if (startBtn) {
    startBtn.textContent = state ? 'Tracking Active' : 'Start Focus Session';
    startBtn.classList.toggle('bg-teal-500', state);
  }
  if (pauseBtn) {
    pauseBtn.classList.toggle('hidden', !state);
  }
}

function initSplash() {
  const splash = document.getElementById('splash');
  if (!splash) return;
  setTimeout(() => {
    splash.style.transition = 'opacity 0.6s ease-out, transform 0.6s ease-out';
    splash.style.opacity = '0';
    splash.style.transform = 'translateY(-20px)';
    setTimeout(() => {
      splash.remove();
      document.dispatchEvent(new CustomEvent('splashRemoved'));
    }, 600);
  }, 2200);
}


function initFocusMode() {
  const toggle = document.getElementById('focusToggle');
  const overlay = document.getElementById('focusOverlay');
  const welcome = document.getElementById('focusWelcome');
  const active = document.getElementById('focusActive');
  const activateBtn = document.getElementById('focusBtn');
  const cancelBtn = document.getElementById('cancelFocus');
  const exitBtn = document.getElementById('exitFocus');
  const content = document.getElementById('focusContent');

  if (!toggle || !overlay || !welcome || !active) return;

  let focusInterval = null;

  function stopEverything() {
    overlay.style.opacity = '0';
    clearInterval(focusInterval);
    setTimeout(() => {
      overlay.classList.add('hidden');
      welcome.classList.remove('hidden');
      active.classList.add('hidden');
    }, 500);
  }

  function startFocusTimer() {
    let passed = 0;
    function updateDisplay() {
      const m = Math.floor(passed / 60);
      const s = passed % 60;
      if (content) {
        content.innerHTML = `
          <div class="text-[140px] md:text-[180px] font-black tabular-nums text-slate-900 tracking-tighter leading-none">${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}</div>
          <p class="text-slate-400 font-bold text-xl md:text-2xl uppercase tracking-[0.4em]">Focus Session Active</p>
        `;
      }
      passed++;
    }
    if (focusInterval) clearInterval(focusInterval);
    focusInterval = setInterval(updateDisplay, 1000);
    updateDisplay();
  }

  toggle.addEventListener('click', () => {
    console.log('Focus Mode Toggle Clicked');
    overlay.classList.remove('hidden');
    welcome.classList.remove('hidden');
    active.classList.add('hidden');
    requestAnimationFrame(() => {
      overlay.style.opacity = '1';
    });
  });

  if (activateBtn) {
    activateBtn.addEventListener('click', () => {
      console.log('Activate Focus Button Clicked');
      welcome.classList.add('hidden');
      active.classList.remove('hidden');
      startFocusTimer();
    });
  }

  const handleStop = () => {
    console.log('Focus Mode Deactivated');
    stopEverything();
  };

  if (cancelBtn) cancelBtn.addEventListener('click', handleStop);
  if (exitBtn) exitBtn.addEventListener('click', handleStop);

  // Global access to stop focus for logout
  window.deactivateFocus = stopEverything;
}

function initGlobalSidebar() {
  const toggle = document.getElementById('sidebarToggle');
  const drawer = document.getElementById('sidebarDrawer');
  const overlay = document.getElementById('sidebarOverlay');
  const close = document.getElementById('closeSidebar');

  if (!toggle || !drawer) return;

  const open = () => {
    drawer.classList.remove('-translate-x-full');
    if (overlay) {
      overlay.classList.remove('hidden');
      setTimeout(() => overlay.style.opacity = '1', 10);
    }
  };

  const shut = () => {
    drawer.classList.add('-translate-x-full');
    if (overlay) {
      overlay.style.opacity = '0';
      setTimeout(() => overlay.classList.add('hidden'), 300);
    }
  };

  toggle.addEventListener('click', open);
  if (close) close.addEventListener('click', shut);
  if (overlay) overlay.addEventListener('click', shut);
}

function initCounters() {
  const counters = document.querySelectorAll('[data-counter]');
  counters.forEach(el => {
    const target = +el.getAttribute('data-target') || 0;
    animateCount(el, target);
  });
}

function animateCount(el, target) {
  const duration = 900;
  const start = 0;
  const startTime = performance.now();
  function tick(now) {
    const elapsed = now - startTime;
    const progress = Math.min(elapsed / duration, 1);
    const value = Math.round(progress * (target - start) + start);
    el.textContent = value;
    if (progress < 1) requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);
}

function initProgressBars() {
  const bars = document.querySelectorAll('[data-progress]');
  bars.forEach(bar => {
    // find associated label if present
    const parent = bar.closest('[data-progress-container]') || bar.parentElement;
    const label = parent.querySelector('[data-progress-label]') || document.querySelector('[data-progress-label]');
    const percent = +document.querySelector('[data-counter][data-target]')?.getAttribute('data-target') || 0;
    // Use data-progress-value if set, otherwise default to 60
    const value = +bar.getAttribute('data-progress-value') || percent || 60;
    // Animate with requestAnimationFrame for smoothness
    setTimeout(() => {
      bar.style.width = value + '%';
      if (label) label.textContent = value + '%';
    }, 120);
  });
}

function initTimer() {
  let timerInterval = null;
  let remaining = 25 * 60;
  const display = document.getElementById('timer');
  const startBtn = document.getElementById('startTimer');
  const stopBtn = document.getElementById('stopTimer');
  function format(t) {
    const m = Math.floor(t / 60).toString().padStart(2, '0');
    const s = (t % 60).toString().padStart(2, '0');
    return `${m}:${s}`;
  }
  if (display) display.textContent = format(remaining);
  if (startBtn) startBtn.addEventListener('click', () => {
    if (timerInterval) return;
    timerInterval = setInterval(() => {
      remaining -= 1;
      if (display) display.textContent = format(remaining);
      if (remaining <= 0) { clearInterval(timerInterval); timerInterval = null; }
    }, 1000);
  });
  if (stopBtn) stopBtn.addEventListener('click', () => {
    if (timerInterval) { clearInterval(timerInterval); timerInterval = null; }
  });
}

function initChart() {
  const ctx = document.getElementById('companyChart');
  if (!ctx) return;
  const chart = new Chart(ctx.getContext('2d'), {
    type: 'line',
    data: {
      labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
      datasets: [{
        label: 'Productivity',
        data: [72, 78, 88, 82, 90, 84, 88],
        borderColor: 'rgba(59,130,246,0.9)',
        backgroundColor: 'rgba(99,102,241,0.08)',
        tension: 0.3,
        fill: true,
      }]
    },
    options: {
      responsive: true,
      plugins: { legend: { display: false } },
      scales: { y: { beginAtZero: false } }
    }
  });
}

// Placeholder: WebSocket hook to receive updates and animate UI changes
function setupWebSocket() {
  // Example:
  // const ws = new WebSocket('ws://localhost:8000/ws/updates/');
  // ws.onmessage = (evt) => { const data = JSON.parse(evt.data); applyRealtimeUpdate(data); }
}

function applyRealtimeUpdate(data) {
  // Find elements and animate changes (count-up, progress change, highlighted flash)
  // e.g. update counters and call animateCount on them with new targets
}

function initSignupForm() {
  const form = document.getElementById('signupForm');
  if (!form) return;
  // Floating label behavior is mostly handled via CSS peer, but add simple validation micro-interaction
  form.addEventListener('submit', (e) => {
    const email = form.querySelector('input[name="email"]');
    const ws = form.querySelector('input[name="workspace_name"]');
    let ok = true;
    [email, ws].forEach(inp => {
      if (!inp.value.trim()) {
        inp.classList.add('ring-2', 'ring-rose-200');
        ok = false;
        setTimeout(() => inp.classList.remove('ring-2', 'ring-rose-200'), 1200);
      }
    });
    if (!ok) e.preventDefault();
  });
}
function initSignOut() {
  const signOutBtn = document.getElementById('signOutBtn');
  if (!signOutBtn) return;

  signOutBtn.addEventListener('click', (e) => {
    e.preventDefault();
    if (confirm('Are you sure you want to sign out?')) {
      if (window.deactivateFocus) window.deactivateFocus();
      if (window.setTracking) window.setTracking(false);

      // Prevent back button
      window.history.pushState(null, "", window.location.href);
      window.onpopstate = function () {
        window.history.pushState(null, "", window.location.href);
      };

      window.location.href = signOutBtn.href;
    }
  });
}
