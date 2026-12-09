// Every deck calls Reveal.initialize(); this wrapper fixes the shared layout so that
// all decks render at the same 1920x1080 design size. Adapted from the CS103 course site.
(function () {
    'use strict';

    if (!window.Reveal || window.Reveal.__cs454LayoutBootstrap) return;

    const initialize = window.Reveal.initialize.bind(window.Reveal);
    window.Reveal.__cs454LayoutBootstrap = true;
    window.Reveal.initialize = function (configuration) {
        return initialize(Object.assign({}, configuration || {}, {
            width: 1920,
            height: 1080,
            margin: 0.018,
            minScale: 0.1,
            maxScale: 1,
            center: false,
            controls: true,
            controlsTutorial: false,
            progress: true,
            slideNumber: 'c/t',
            touch: true,
            hash: true,
            transition: 'fade',
            backgroundTransition: 'fade',
            // Reveal's own scroll view would take over narrow screens; reader mode handles them.
            scrollActivationWidth: null
        }));
    };
}());
