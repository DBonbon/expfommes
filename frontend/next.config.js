const { i18n } = require('./next-i18next.config');
const { withSentryConfig } = require('@sentry/nextjs');

const basePath = '';

let nextConfig = {
    trailingSlash: true,
    productionBrowserSourceMaps: true,
    basePath,
    i18n,
    // Add this images configuration
    images: {
        domains: ['localhost', 'api.local.test'],
        remotePatterns: [
            {
                protocol: 'http',
                hostname: 'localhost',
                pathname: '/wt/media/**',
            },
            {
                protocol: 'http',
                hostname: 'api.local.test',
                pathname: '/wt/media/**',
            },
        ],
    },
    // Add ESLint configuration to continue build despite warnings
    eslint: {
        // Warning: This allows production builds to successfully complete even if
        // your project has ESLint errors.
        ignoreDuringBuilds: true,
    },
};

// Keep your existing Sentry configuration
const sentryWebpackPluginOptions = {
    silent: true,
    dryRun: process.env.IGNORE_SENTRY ? true : false,
    org: 'your-sentry-organization',
    project: 'your-sentry-project',
};

const sentryOptions = {
    widenClientFileUpload: true,
    transpileClientSDK: false,
    tunnelRoute: '/monitoring',
    hideSourceMaps: true,
    disableLogger: true,
};

const withSentry = (cnf) =>
    withSentryConfig(cnf, sentryWebpackPluginOptions, sentryOptions);

module.exports = () => {
    // Sentry must be last
    const plugins = []; // withSentry];
    return plugins.reduce((acc, plugin) => plugin(acc), {
        ...nextConfig,
    });
};