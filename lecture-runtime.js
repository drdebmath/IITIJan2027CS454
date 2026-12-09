// Loads everything a lecture deck needs, in order: the course data, the concept tree,
// Reveal.js (local copy in vendor/reveal, CDN fallback) and the layout bootstrap.
// Adapted from the CS103 course site.
(function () {
    'use strict';

    const local = 'vendor/reveal';
    const cdn = 'https://cdn.jsdelivr.net/npm/reveal.js@5.1.0';

    try {
        const saved = window.localStorage.getItem('cs454-theme');
        const theme = saved === 'dark' || saved === 'light'
            ? saved
            : (window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
        document.documentElement.dataset.courseTheme = theme;
        document.documentElement.style.colorScheme = theme;
    } catch (error) {
        document.documentElement.dataset.courseTheme = 'light';
    }

    const style = (path) => `<link rel="stylesheet" href="${local}/${path}" onerror="this.onerror=null;this.href='${cdn}/${path}'">`;
    const script = (path) => `<script src="${path}"></script>`;
    const fallback = (globalName, path) => `<script>if (!window.${globalName}) document.write('<script src="${cdn}/${path}"><\\/script>');</script>`;

    document.write([
        script('course-data.js'),
        script('course-concepts.js'),
        style('dist/reveal.css'),
        script(`${local}/dist/reveal.js`),
        fallback('Reveal', 'dist/reveal.js'),
        script('lecture-layout-bootstrap.js')
    ].join('\n'));
}());
