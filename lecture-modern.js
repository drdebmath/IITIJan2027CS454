// Deck behaviour for the CS454/654 lecture slides, adapted from the CS103 course site.
// Outside full screen a deck reads as a scrolling page of slides (reader mode); in full
// screen it is a Reveal.js presentation. Also: the bottom deck bar, the light/dark theme,
// "Main point · detail" headings, step-through figures, embedded simulators, and opening
// the slide named in the URL hash (the concept tree links to slides this way).
(function () {
    'use strict';

    const data = window.CS454Data || { lectures: [] };
    const deckFile = window.location.pathname.split('/').pop() || '';
    const lectures = data.lectures || [];
    const index = lectures.findIndex((lecture) => lecture.file === deckFile);
    const lecture = lectures[index] || null;
    const previousLecture = index > 0 ? lectures[index - 1] : null;
    const nextLecture = index >= 0 && index < lectures.length - 1 ? lectures[index + 1] : null;
    const themeKey = 'cs454-theme';
    const simBase = 'https://debasishpattanayak.com/';
    const embedded = window.self !== window.top;
    const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
    const windowFullscreen = window.matchMedia('(display-mode: fullscreen)');
    const revealElement = document.querySelector('.reveal');
    // Read the requested slide before Reveal rewrites the hash.
    const initialHash = window.location.hash;
    let revealReady = false;
    let prepared = false;
    let readerMode = false;
    let scrollFrame = 0;
    let settleTimer = 0;

    document.body.classList.add('course-modern');
    if (embedded) document.body.classList.add('course-embedded');

    const pad = (number) => String(number).padStart(2, '0');

    function storedTheme() {
        try {
            const saved = window.localStorage.getItem(themeKey);
            if (saved === 'dark' || saved === 'light') return saved;
        } catch (error) { /* storage unavailable */ }
        return window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
    }

    function icon(name, label) {
        const glyphs = { home: '⌂', previous: '←', next: '→', concepts: '◇', fullscreen: '⛶', theme: document.documentElement.dataset.courseTheme === 'dark' ? '☀' : '◐' };
        return `<span class="course-control-icon" aria-hidden="true">${glyphs[name]}</span><span class="course-control-label">${label}</span>`;
    }

    function loadSimulators() {
        const theme = document.documentElement.dataset.courseTheme === 'dark' ? 'dark' : 'light';
        document.querySelectorAll('iframe[data-sim]').forEach((frame) => {
            const src = `${simBase}${frame.dataset.sim}&theme=${theme}`;
            if (frame.getAttribute('src') !== src) frame.setAttribute('src', src);
        });
    }

    function applyTheme(theme, persist) {
        const normalized = theme === 'dark' ? 'dark' : 'light';
        document.documentElement.dataset.courseTheme = normalized;
        document.documentElement.style.colorScheme = normalized;
        if (persist) {
            try { window.localStorage.setItem(themeKey, normalized); } catch (error) { /* storage unavailable */ }
        }
        const button = document.getElementById('course-theme-button');
        if (button) {
            const next = normalized === 'dark' ? 'light' : 'dark';
            button.innerHTML = icon('theme', next === 'dark' ? 'Dark' : 'Light');
            button.setAttribute('aria-label', `Use ${next} mode`);
            button.title = `Use ${next} mode`;
        }
        if (prepared) loadSimulators();
    }

    applyTheme(document.documentElement.dataset.courseTheme || storedTheme(), false);

    function createDeckBar() {
        if (!revealElement || revealElement.querySelector('.course-deck-bar')) return;
        const bar = document.createElement('nav');
        bar.className = 'course-deck-bar';
        bar.setAttribute('aria-label', 'Lecture and slide navigation');
        const title = lecture ? lecture.title : document.title;
        bar.innerHTML = `
            <a class="course-deck-home" href="index.html" aria-label="Course home">${icon('home', 'Course')}</a>
            <a class="course-lecture-prev${previousLecture ? '' : ' is-disabled'}" href="${previousLecture ? previousLecture.file : '#'}" aria-label="${previousLecture ? `Previous lecture: ${previousLecture.title}` : 'No previous lecture'}">${icon('previous', 'Lecture')}</a>
            <button class="course-slide-prev" id="course-slide-prev" type="button" aria-label="Previous slide">${icon('previous', 'Slide')}</button>
            <span class="course-deck-title"><small id="course-deck-location">${lecture ? `Lecture ${pad(lecture.id)} · outline` : 'Outline'}</small><strong>${title}</strong></span>
            <button class="course-slide-next" id="course-slide-next" type="button" aria-label="Next slide">${icon('next', 'Slide')}</button>
            <a class="course-lecture-next${nextLecture ? '' : ' is-disabled'}" href="${nextLecture ? nextLecture.file : '#'}" aria-label="${nextLecture ? `Next lecture: ${nextLecture.title}` : 'No next lecture'}">${icon('next', 'Lecture')}</a>
            <a class="course-concepts-link" href="index.html#concepts">${icon('concepts', 'Concepts')}</a>
            <button class="course-theme-button" id="course-theme-button" type="button">${icon('theme', 'Theme')}</button>
            <button class="course-fullscreen-button" id="course-fullscreen-button" type="button">${icon('fullscreen', 'Present')}</button>
        `;
        revealElement.appendChild(bar);
        bar.querySelector('#course-slide-prev').addEventListener('click', () => navigateSlide(-1));
        bar.querySelector('#course-slide-next').addEventListener('click', () => navigateSlide(1));
        bar.querySelector('#course-theme-button').addEventListener('click', () => applyTheme(document.documentElement.dataset.courseTheme === 'dark' ? 'light' : 'dark', true));
        bar.querySelector('#course-fullscreen-button').addEventListener('click', toggleFullscreen);
        if (!(revealElement.requestFullscreen || revealElement.webkitRequestFullscreen)) bar.querySelector('#course-fullscreen-button').hidden = true;
        applyTheme(document.documentElement.dataset.courseTheme, false);
    }

    function createNavigationSlide() {
        const slides = document.querySelector('.reveal .slides');
        if (!slides || slides.querySelector('.course-navigation-slide')) return;
        const section = document.createElement('section');
        section.className = 'course-navigation-slide';
        section.innerHTML = `
            <span class="course-kicker">Course navigation</span>
            <h2>${nextLecture ? `Next: ${nextLecture.title}` : 'End of the lecture outlines'}</h2>
            <nav class="lecture-end-nav" aria-label="End of lecture navigation">
                ${previousLecture ? `<a href="${previousLecture.file}"><span>← Previous</span><strong>${previousLecture.title}</strong></a>` : '<span class="is-disabled">No previous lecture</span>'}
                ${nextLecture ? `<a href="${nextLecture.file}"><span>Next →</span><strong>${nextLecture.title}</strong></a>` : '<span class="is-disabled">No next lecture</span>'}
                <a href="index.html#lectures"><span>Course home</span><strong>All lectures</strong></a>
                <a href="index.html#concepts"><span>Concept tree</span><strong>Assumptions and prerequisites</strong></a>
            </nav>`;
        slides.appendChild(section);
    }

    function leafSlides() {
        return Array.from(document.querySelectorAll('.reveal .slides > section'));
    }

    function fullscreenElement() {
        return document.fullscreenElement || document.webkitFullscreenElement || null;
    }

    function displayFullscreen() {
        return Boolean(fullscreenElement()) || windowFullscreen.matches;
    }

    function updateFullscreenUI() {
        const active = displayFullscreen();
        document.body.classList.toggle('course-fullscreen', active);
        const button = document.getElementById('course-fullscreen-button');
        if (button) button.innerHTML = icon('fullscreen', active ? 'Exit' : 'Present');
    }

    async function toggleFullscreen() {
        try {
            if (fullscreenElement()) {
                const exit = document.exitFullscreen || document.webkitExitFullscreen;
                if (exit) await exit.call(document);
            } else {
                const request = revealElement.requestFullscreen || revealElement.webkitRequestFullscreen;
                if (request) await request.call(revealElement);
            }
        } catch (error) {
            console.warn('Full-screen mode was unavailable.', error);
        }
        window.setTimeout(applyDisplayMode, 150);
    }

    function nearestReaderSlide() {
        const slides = leafSlides();
        if (!slides.length) return null;
        const targetY = window.innerHeight * 0.34;
        return slides.reduce((nearest, slide) => {
            const distance = Math.abs(slide.getBoundingClientRect().top - targetY);
            return !nearest || distance < nearest.distance ? { slide, distance } : nearest;
        }, null).slide;
    }

    function currentSlide() {
        if (readerMode) return nearestReaderSlide();
        return window.Reveal && window.Reveal.getCurrentSlide ? window.Reveal.getCurrentSlide() : leafSlides()[0];
    }

    function updateSlideUI(slide) {
        const active = slide || currentSlide();
        if (!active) return;
        const slides = leafSlides();
        const position = Math.max(0, slides.indexOf(active));
        const location = document.getElementById('course-deck-location');
        if (location) location.textContent = `${lecture ? `Lecture ${pad(lecture.id)} · ` : ''}Slide ${position + 1} of ${slides.length}`;
        const previous = document.getElementById('course-slide-prev');
        const next = document.getElementById('course-slide-next');
        if (previous) previous.disabled = position === 0;
        if (next) next.disabled = position >= slides.length - 1;
    }

    function navigateSlide(direction) {
        if (readerMode) {
            const slides = leafSlides();
            const position = Math.max(0, slides.indexOf(nearestReaderSlide()));
            const target = slides[Math.max(0, Math.min(slides.length - 1, position + direction))];
            if (target) target.scrollIntoView({ behavior: reduceMotion.matches ? 'auto' : 'smooth', block: 'start' });
        } else if (window.Reveal) {
            if (direction < 0) window.Reveal.prev();
            else window.Reveal.next();
        }
    }

    function openSlide(target) {
        if (!target || !window.Reveal) return;
        target.classList.add('course-requested-slide');
        if (readerMode) {
            target.scrollIntoView({ block: 'start' });
            updateSlideUI(target);
            return;
        }
        const indices = window.Reveal.getIndices(target);
        if (indices) window.Reveal.slide(indices.h, indices.v, indices.f);
    }

    function requestedSlide() {
        const name = decodeURIComponent(initialHash.replace(/^#\/?/, ''));
        if (!name || /^[0-9/]+$/.test(name)) return null;
        const element = document.getElementById(name);
        return element ? element.closest('.reveal .slides > section') : null;
    }

    function applyDisplayMode() {
        if (!revealReady || !window.Reveal) return;
        window.clearTimeout(settleTimer);
        settleTimer = window.setTimeout(() => {
            if (revealReady && window.Reveal && !readerMode) window.Reveal.layout();
        }, 320);
        const shouldRead = !embedded && !displayFullscreen();
        if (shouldRead === readerMode) {
            updateFullscreenUI();
            if (!readerMode) window.Reveal.layout();
            return;
        }
        const anchor = currentSlide();
        const indices = anchor && window.Reveal.getIndices ? window.Reveal.getIndices(anchor) : null;
        readerMode = shouldRead;
        document.body.classList.toggle('course-reader-mode', readerMode);
        document.documentElement.classList.toggle('course-reader-root', readerMode);
        window.Reveal.configure({
            disableLayout: readerMode,
            controls: !readerMode,
            progress: !readerMode,
            keyboard: !readerMode,
            touch: !readerMode,
            slideNumber: readerMode ? false : 'c/t',
            scrollActivationWidth: null
        });
        if (!readerMode) {
            window.Reveal.sync();
            if (indices) window.Reveal.slide(indices.h, indices.v, indices.f);
            window.Reveal.layout();
        } else {
            leafSlides().forEach((section) => {
                section.removeAttribute('hidden');
                section.removeAttribute('aria-hidden');
            });
            window.requestAnimationFrame(() => {
                if (anchor) anchor.scrollIntoView({ block: 'start' });
                updateSlideUI(anchor);
            });
        }
        updateFullscreenUI();
    }

    // "Main point · supporting detail": the detail gets its own smaller line.
    function splitHeadingSubtitles() {
        document.querySelectorAll('.reveal .slides h2').forEach((heading) => {
            if (heading.querySelector('.course-heading-subtitle')) return;
            const node = Array.from(heading.childNodes).reverse().find((child) => child.nodeType === Node.TEXT_NODE && child.textContent.includes(' · '));
            if (!node) return;
            const at = node.textContent.indexOf(' · ');
            const subtitle = document.createElement('span');
            subtitle.className = 'course-heading-subtitle';
            subtitle.textContent = node.textContent.slice(at + 3).trim();
            node.textContent = node.textContent.slice(0, at);
            heading.append(subtitle);
        });
    }

    // <figure data-course-stepper> around one SVG whose children are <g data-step="0">, ...:
    // one frame at a time, with Play, Step and Reset.
    function setupSteppers() {
        document.querySelectorAll('.reveal [data-course-stepper]').forEach((figure) => {
            const frames = Array.from(figure.querySelectorAll('[data-step]'))
                .sort((left, right) => Number(left.dataset.step) - Number(right.dataset.step));
            if (!frames.length || figure.querySelector('.course-stepper-controls')) return;
            let current = 0;
            let timer = null;
            const controls = document.createElement('div');
            controls.className = 'course-stepper-controls';
            controls.innerHTML = '<button type="button" data-action="play">Play</button>'
                + '<button type="button" data-action="step">Step</button>'
                + '<button type="button" data-action="reset">Reset</button>'
                + '<span class="course-stepper-count" aria-live="polite"></span>';
            const play = controls.querySelector('[data-action="play"]');
            const count = controls.querySelector('.course-stepper-count');
            const show = (at) => {
                current = at;
                frames.forEach((frame, i) => frame.classList.toggle('is-current', i === at));
                count.textContent = `Step ${at + 1} of ${frames.length}`;
            };
            const stop = () => { window.clearInterval(timer); timer = null; play.textContent = 'Play'; };
            const advance = () => { if (current < frames.length - 1) show(current + 1); else stop(); };
            controls.addEventListener('click', (event) => {
                const action = event.target.closest('button')?.dataset.action;
                if (action === 'step') { stop(); advance(); }
                if (action === 'reset') { stop(); show(0); }
                if (action === 'play') {
                    if (timer) { stop(); return; }
                    if (current === frames.length - 1) show(0);
                    play.textContent = 'Pause';
                    timer = window.setInterval(advance, 1400);
                }
            });
            figure.append(controls);
            show(0);
        });
    }

    function prepareDeck() {
        if (prepared || !revealReady || !window.Reveal) return;
        prepared = true;
        splitHeadingSubtitles();
        setupSteppers();
        loadSimulators();
        window.Reveal.sync();
        window.Reveal.layout();
        applyDisplayMode();
        updateSlideUI(currentSlide());
        const target = requestedSlide();
        if (target) window.requestAnimationFrame(() => openSlide(target));
    }

    function onRevealReady() {
        if (revealReady) return;
        revealReady = true;
        window.Reveal.on('slidechanged', (event) => updateSlideUI(event.currentSlide));
        if (document.readyState === 'complete') window.requestAnimationFrame(prepareDeck);
        else window.addEventListener('load', () => window.requestAnimationFrame(prepareDeck), { once: true });
        window.setTimeout(prepareDeck, 1800);
    }

    createNavigationSlide();
    createDeckBar();

    if (window.Reveal && typeof window.Reveal.on === 'function') {
        if (typeof window.Reveal.isReady === 'function' && window.Reveal.isReady()) onRevealReady();
        else window.Reveal.on('ready', onRevealReady);
    }

    window.addEventListener('scroll', () => {
        if (!readerMode || scrollFrame) return;
        scrollFrame = window.requestAnimationFrame(() => { scrollFrame = 0; updateSlideUI(nearestReaderSlide()); });
    }, { passive: true });
    window.addEventListener('resize', applyDisplayMode, { passive: true });
    window.addEventListener('storage', (event) => {
        if (event.key === themeKey && (event.newValue === 'light' || event.newValue === 'dark')) applyTheme(event.newValue, false);
    });
    document.addEventListener('fullscreenchange', applyDisplayMode);
    document.addEventListener('webkitfullscreenchange', applyDisplayMode);
    if (typeof windowFullscreen.addEventListener === 'function') windowFullscreen.addEventListener('change', applyDisplayMode);
    document.addEventListener('keydown', (event) => {
        const typing = event.target.closest?.('input, textarea, select, [contenteditable="true"]');
        if (typing) return;
        if (!event.shiftKey) {
            if (event.key.toLowerCase() === 'f' && readerMode) { event.preventDefault(); toggleFullscreen(); }
            return;
        }
        if (event.key === 'ArrowLeft' && previousLecture) window.location.assign(previousLecture.file);
        if (event.key === 'ArrowRight' && nextLecture) window.location.assign(nextLecture.file);
    });
}());
