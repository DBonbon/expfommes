// components/LanguageSwitcher/LanguageSwitcher.js
import React, { useState, useRef, useEffect } from 'react';
import { FaGlobe } from 'react-icons/fa';
import Flag from 'react-world-flags';
import { useRouter } from 'next/router';
import { usePageContext } from '../../api/PageContext';
import s from './LanguageSwitcher.module.css';

const LanguageSwitcher = () => {
    const [dropdownOpen, setDropdownOpen] = useState(false);
    const [countryMapping, setCountryMapping] = useState({});
    const router = useRouter();
    const dropdownRef = useRef(null);
    
    const { available_locales, current_locale, translations } = usePageContext();
    
    console.log('LanguageSwitcher Context:', { available_locales, current_locale, translations });

    useEffect(() => {
        fetch('/language-country-mapping.json')
            .then((res) => res.json())
            .then((data) => setCountryMapping(data))
            .catch((error) => console.error("Error loading language-country mapping:", error));
    }, []);

    useEffect(() => {
        const handleClickOutside = (event) => {
            if (dropdownRef.current && !dropdownRef.current.contains(event.target)) {
                setDropdownOpen(false);
            }
        };
        document.addEventListener('mousedown', handleClickOutside);
        return () => document.removeEventListener('mousedown', handleClickOutside);
    }, []);

    const getLocalizedPath = (targetLocale) => {
        const currentPath = router.asPath;
        const currentCode = current_locale?.languageCode || 'en';

        return currentPath.replace(
            new RegExp(`^/${currentCode}`),
            `/${targetLocale}`
        );
    };

    if (!available_locales?.length) {
        return null;
    }

    return (
        <div className={s.Root} ref={dropdownRef}>
            <button 
                className={s.LanguageButton} 
                onClick={() => setDropdownOpen(!dropdownOpen)}
                aria-label="Toggle language menu"
            >
                <FaGlobe style={{ width: '20px', height: 'auto', color: 'black' }} />
            </button>
            {dropdownOpen && (
                <ul className={s.LanguageList}>
                    {available_locales.map((locale) => (
                        <li key={locale.languageCode} className={s.LanguageItem}>
                            <a 
                                href={getLocalizedPath(locale.languageCode)} 
                                className={s.LanguageLink}
                            >
                                <Flag
                                    code={countryMapping[locale.languageCode] || 'US'}
                                    style={{ width: '20px', height: 'auto', marginRight: '8px' }}
                                />
                                {locale.languageName}
                            </a>
                        </li>
                    ))}
                </ul>
            )}
        </div>
    );
};

export default LanguageSwitcher;