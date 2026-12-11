odoo.define('isur_branding.dark_mode', function (require) {
    "use strict";

    const rpc = require('web.rpc');
    const session = require('web.session');

    function applyDarkMode(dark) {
        if (dark) {
            document.body.classList.add('isur-dark');
            localStorage.setItem('isur_dark_mode', '1');
        } else {
            document.body.classList.remove('isur-dark');
            localStorage.setItem('isur_dark_mode', '0');
        }
    }

    function toggleDarkMode() {
        rpc.query({
            route: '/isur/dark_mode/toggle',
            params: {},
        }).then(function (result) {
            if (result.ok) {
                applyDarkMode(result.dark);
            }
        });
    }

    // Exponer para onclick en user menu
    window.isur_toggle_dark_mode = toggleDarkMode;

    // Aplicar al cargar (prevenir FOUC)
    $(document).ready(function () {
        const cached = localStorage.getItem('isur_dark_mode');
        if (cached === '1') {
            document.body.classList.add('isur-dark');
        }
    });

    return {
        applyDarkMode: applyDarkMode,
        toggleDarkMode: toggleDarkMode,
    };
});
