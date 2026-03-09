// next-i18next.config.js
const { LOCALES, DEFAULT_LOCALE } = require('./i18n/locales');

module.exports = {
    i18n: {
        defaultLocale: DEFAULT_LOCALE,
        locales: LOCALES,
        localeDetection: false,
    },
};