import React, { useState, useRef, useEffect } from 'react';
import PropTypes from 'prop-types';
import { FaGlobe } from 'react-icons/fa';
import s from './LanguageSwitcher.module.css';
import { useRouter } from 'next/router';
import Flag from 'react-world-flags';

const LanguageSwitcher = ({ locales = [] }) => {
    const [dropdownOpen, setDropdownOpen] = useState(false);
    const [countryMapping, setCountryMapping] = useState({});
    const router = useRouter();
    const currentPath = router.asPath;
    const dropdownRef = useRef(null); // Create a ref for the dropdown menu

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

        document.addEventListener('mousedown', handleClickOutside); // Add event listener on mount
        return () => document.removeEventListener('mousedown', handleClickOutside); // Cleanup on unmount
    }, []);

    const getLocalizedPath = (localeCode) => {
        const pathWithoutLang = currentPath.replace(/^\/[a-z]{2}/, '');
        return `/${localeCode}${pathWithoutLang}`;
    };

    const toggleDropdown = () => {
        setDropdownOpen((prev) => !prev);
    };

    return (
        <div className={s.Root} ref={dropdownRef}> {/* Attach ref to root element */}
            <button className={s.LanguageButton} onClick={toggleDropdown}>
                <FaGlobe style={{ width: '20px', height: 'auto', color: 'black' }} />
            </button>

            {dropdownOpen && (
                <ul className={s.LanguageList}>
                    {locales.map((locale) => (
                        <li key={locale.languageCode} className={s.LanguageItem}>
                            <a href={getLocalizedPath(locale.languageCode)} className={s.LanguageLink}>
                                <Flag
                                    code={countryMapping[locale.languageCode] || 'US'}
                                    style={{ width: '20px', height: 'auto', marginRight: '8px' }}
                                />
                                {locale.languageCode.toUpperCase()}
                            </a>
                        </li>
                    ))}
                </ul>
            )}
        </div>
    );
};

LanguageSwitcher.propTypes = {
    locales: PropTypes.arrayOf(
        PropTypes.shape({
            languageCode: PropTypes.string.isRequired,
            languageName: PropTypes.string.isRequired,
        })
    ),
};

export default LanguageSwitcher;
