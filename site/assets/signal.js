'use strict';
(() => {
  const byId = id => document.getElementById(id);
  const cinema = byId('cinema');
  const screen = byId('screen');
  const listen = byId('listen-status');
  const status = byId('directions');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const toneButtons = Array.from(document.querySelectorAll('[data-factor]'));
  const hands = [byId('first'), byId('second')];
  const ribbons = [byId('cinnamon'), byId('vanilla')];
  const play = byId('perform');
  const notes = [0, 3, 7, 10, 12];
  const patterns = [[], []];
  let context, current, bus, handle;

  // The plain links still take visitors to the right second without JavaScript.
  if (typeof cinema.showModal === 'function') {
    document.querySelectorAll('[data-watch]').forEach(link => {
      link.addEventListener('click', e => {
        if (e.button || e.metaKey || e.altKey || e.ctrlKey || e.shiftKey) return;
        e.preventDefault();
        stop();
        const start = link.dataset.watch;
        const frame = document.createElement('iframe');
        frame.title = 'The Keeper of Sweet Street';
        frame.referrerPolicy = 'strict-origin-when-cross-origin';
        frame.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
        frame.allowFullscreen = true;
        frame.src = 'https://www.youtube-nocookie.com/embed/' + cinema.dataset.film
          + '?autoplay=1&playsinline=1&start=' + start;
        byId('direct').href = link.href;
        cinema.showModal();
        screen.replaceChildren(frame);
      });
    });
    cinema.querySelector('.close').onclick = () => cinema.close();
    cinema.onclick = e => {
      const rect = cinema.getBoundingClientRect();
      if (e.clientX < rect.left || e.clientX > rect.right ||
          e.clientY < rect.top || e.clientY > rect.bottom) cinema.close();
    };
    cinema.onclose = () => screen.replaceChildren();
  }

  function voice() {
    const Audio = window.AudioContext || window.webkitAudioContext;
    if (!Audio) return;
    try {
      if (!context) context = new Audio();
      if (context.state === 'suspended') context.resume().catch(() => {});
      if (!bus) {
        bus = context.createGain();
        bus.connect(context.destination);
      }
    } catch { /* The same timed lights work without audio. */ }
  }

  function chime(delay, pitch, pan, gain = .055) {
    if (!bus) return;
    const t = context.currentTime + delay;
    const amplitude = context.createGain();
    amplitude.gain.setValueAtTime(.0001, t);
    amplitude.gain.exponentialRampToValueAtTime(gain, t + .009);
    amplitude.gain.exponentialRampToValueAtTime(.0001, t + 1.44);
    if (context.createStereoPanner) {
      const position = context.createStereoPanner();
      position.pan.value = pan;
      amplitude.connect(position).connect(bus);
    } else amplitude.connect(bus);
    const osc = context.createOscillator();
    osc.frequency.value = 261.626 * (2 ** (pitch / 12));
    osc.connect(amplitude);
    osc.start(t);
    osc.stop(t + 1.5);
  }

  const times = JSON.parse(byId('pulse').dataset.times);
  function dot(parent, x) {
    const el = document.createElement('i');
    el.style.left = (100*x) + '%';
    parent.append(el);
    return el;
  }
  const lights = times.map((t, i) => {
    const el = dot(byId('pulse'),t / times.at(-1));
    if (i >= 5 && i < 10) el.className = 'sea';
    return el;
  });

  function stop() {
    cancelAnimationFrame(handle);
    if (bus) bus.disconnect();
    bus = null;
    if (current) current();
    current = null;
  }

  function run(seconds, draw, done) {
    const start = performance.now();
    const frame = now => {
      const elapsed = (now - start)/1000;
      draw(Math.min(1,elapsed/seconds));
      if (elapsed < seconds) handle = requestAnimationFrame(frame);
      else { current = null; done(true); }
    };
    current = () => done(false);
    frame(start);
  }

  toneButtons.forEach(button => {
    const factor = Number(button.dataset.factor);
    const label = button.innerHTML;
    button.onclick = () => {
      const playing = button.classList.contains('active');
      stop();
      if (playing) return;
      voice();
      button.classList.add('active');
      button.textContent = 'Stop';
      listen.textContent = 'Five clicks, a long pause, then two more groups of five.';
      times.forEach((t,i) => {
        const second = i >= 5 && i < 10;
        chime(t*factor, notes[i%5] + (second ? 12 : 0), second ? .55 : -.55);
      });
      const duration = times.at(-1)*factor + .42;
      run(duration, progress => {
        lights.forEach((el,i) => {
          const dt = progress*duration-times[i]*factor;
          el.classList.toggle('on',dt>=0 && dt<.145);
        });
      }, ended => {
        lights.forEach(el => el.classList.remove('on'));
        button.classList.remove('active');
        button.innerHTML = label;
        listen.textContent = ended ? (duration-.42).toFixed(2)+' seconds from the first click to the last.'
          : 'Stopped. Choose either timing to play again.';
      });
    };
  });

  function normalized(row) {
    const span = row.at(-1) - row[0];
    return row.map(t => span ? (t-row[0])/span : 0);
  }
  function resetStrands() {
    patterns.forEach((row, h) => {
      ribbons[h].replaceChildren();
      normalized(row).forEach(x => dot(ribbons[h], h ? 1-x : x));
    });
  }
  function reset() {
    stop();
    byId('meetings').replaceChildren();
    hands.forEach((button,h) => {
      patterns[h].length = 0;
      button.disabled = h !== 0;
      button.querySelector('span').textContent = '0 of 5';
    });
    play.disabled = true;
    resetStrands();
    status.textContent = 'Tap Cinnamon five times. You can also use the space bar.';
  }
  hands.forEach((button,h) => {
    button.onclick = () => {
      const t = performance.now();
      const row = patterns[h];
      if (row.length >= 5 || (row.length && t - row.at(-1) < 65)) return;
      if (current) stop();
      voice();
      chime(0, notes[row.length]+h*12, h ? .4 : -.4);
      row.push(t);
      resetStrands();
      button.querySelector('span').textContent = row.length + ' of 5';
      if (row.length < 5) return;
      button.disabled = true;
      if (h === 0) {
        hands[1].disabled = false;
        hands[1].focus({preventScroll:true});
        status.textContent = 'Your turn, Vanilla. Answer with five taps of your own.';
      } else {
        play.disabled = false;
        play.focus({preventScroll:true});
        status.textContent = 'Ready. Watch both ends of the ribbons halfway through.';
      }
    };
  });
  play.onclick = () => {
    const playing = play.classList.contains('active');
    stop();
    if (playing) return;
    voice();
    play.classList.add('active');
    play.querySelector('span').textContent = 'Stop duet';
    status.textContent = 'Each of Cinnamon’s five notes meets all five of Vanilla’s.';
    const [a,b] = patterns.map(normalized);
    const crossings = [];
    const duration = 10;
    byId('meetings').replaceChildren();
    a.forEach((x,i) => b.forEach((y,j) => {
      // The moving holes have positions .5+x-t and .5-y+t, in ribbon lengths.
      const when = (x+y)/2;
      const position = .5+(x-y)/2;
      const mark = dot(byId('meetings'),position);
      mark.hidden = true;
      crossings.push({when,mark});
      chime(duration*when, notes[i]+notes[j], x-y, .033);
    }));
    const holes = ribbons.map(ribbon => Array.from(ribbon.children));
    run(duration+.64, progress => {
      const t = progress*(duration+.64)/duration;
      if (!reduced.matches) [a,b].forEach((row,h) => row.forEach((x,i) => {
        const pos = .5+(h ? t-x : x-t);
        holes[h][i].style.left = (pos*100)+'%';
        holes[h][i].hidden = pos<0 || pos>1;
      }));
      crossings.forEach(({when,mark}) => {
        mark.hidden = t < when || t > when+.057;
        mark.classList.toggle('on',!mark.hidden && !reduced.matches);
      });
    }, ended => {
      resetStrands();
      byId('meetings').replaceChildren();
      play.classList.remove('active');
      play.querySelector('span').textContent = 'Play our duet';
      status.textContent = ended ? '25 meetings. At five seconds, both ends lit up together.' : 'Stopped. Both parts are ready to play again.';
    });
  };
  byId('start-over').onclick = () => { reset(); hands[0].focus({preventScroll:true}); };
  document.addEventListener('visibilitychange', () => { if (document.hidden) stop(); });
  byId('listening').hidden = false;
  byId('instrument').hidden = false;
})();
