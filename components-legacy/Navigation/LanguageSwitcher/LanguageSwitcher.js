// components/LanguageSwitcher/LanguageSwitcher.js
import React, { useState, useEffect } from 'react';
import { FaGlobe } from 'react-icons/fa';
import Flag from 'react-world-flags';
import { useRouter } from 'next/router';
import { usePageContext } from '../../../api/PageContext';

const LanguageSwitcher = () => {
    const [countryMapping, setCountryMapping] = useState({});
    const router = useRouter();
    const { available_locales, current_locale, translations } = usePageContext();

    useEffect(() => {
        fetch('/language-country-mapping.json')
            .then((res) => res.json())
            .then((data) => setCountryMapping(data))
            .catch((error) => console.error("Error loading language-country mapping:", error));
    }, []);

    const switchLanguage = (languageCode) => {
        const currentPath = router.asPath;
        const newPath = currentPath.startsWith('/en') || currentPath.startsWith('/fr') || currentPath.startsWith('/es')
            ? currentPath.replace(/^\/[a-z]{2}/, `/${languageCode}`)
            : `/${languageCode}${currentPath}`;
        router.push(newPath);
    };

    if (!available_locales || available_locales.length <= 1) {
        return null;
    }

    return (
        <div className="header-language-menu">
            <button
                className="header-language-button"
                aria-label="Switch language"
            >
                <FaGlobe className="icon-sm" />
            </button>
            <div className="header-language-dropdown">
                <ul className="language-dropdown-list">
                    {available_locales.map((locale) => (
                        <li key={locale.languageCode} className="language-dropdown-item">
                            <button
                                onClick={() => switchLanguage(locale.languageCode)}
                                className="language-dropdown-link"
                            >
                                <Flag
                                    code={countryMapping[locale.languageCode] || 'us'}
                                    className="language-flag"
                                />
                                <span className="language-code">
                                    {locale.languageCode.toUpperCase()}
                                </span>
                            </button>
                        </li>
                    ))}
                </ul>
            </div>
        </div>
    );
};

export default LanguageSwitcher;