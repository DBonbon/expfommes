// components/Navigation/HeaderActions/HeaderActions.js
import React, { useState } from 'react';
import PropTypes from 'prop-types';
import LanguageSwitcher from '../LanguageSwitcher';
import { FaUser, FaBars, FaSearch } from 'react-icons/fa';
import { useAuth } from '../../../contexts/AuthContext';
import BaseAvatar from '../../Base/BaseAvatar/BaseAvatar';

const HeaderActions = ({
    onMenuToggle,
    isMenuOpen = false
}) => {
    const [searchQuery, setSearchQuery] = useState('');
    const { user, isAuthenticated, logout } = useAuth();

    // Determine if photo is a real user photo or default
    const isDefaultPhoto = user?.photo?.includes('default-user-avatar.png');
    const userPhoto = isDefaultPhoto ? null : user?.photo;

    // Build user name for initials: "FirstName LastName" or display_name
    const userName = user?.first_name && user?.last_name
        ? `${user.first_name} ${user.last_name}`
        : user?.display_name || user?.username;

    // Debug logging
    console.log('🔍 HeaderActions - Auth State:', {
        isAuthenticated,
        user,
        hasUser: !!user,
        userName,
        photo: user?.photo,
        isDefaultPhoto,
        userPhoto
    });

    // Conditional menu links based on authentication state
    const authLinks = isAuthenticated
        ? [
            { title: 'Profile', url: '/auth/profile' },
            { title: 'Logout', action: 'logout' }, // Special case for logout
          ]
        : [
            { title: 'Login', url: '/auth/login' },
            { title: 'Register', url: '/auth/register' },
          ];

    const handleSearchSubmit = (e) => {
        e.preventDefault();
        if (searchQuery.trim()) {
            window.location.href = `/search?q=${encodeURIComponent(searchQuery)}`;
        }
    };

    const handleLinkClick = (e, link) => {
        if (link.action === 'logout') {
            e.preventDefault();
            logout();
        }
        // For regular links, let the default anchor behavior handle navigation
    };

    return (
        <div className="header-actions">
            {/* Search Menu - Hover activated like user menu */}
            <div className="header-search-menu">
                <button 
                    className="header-search-button"
                    aria-label="Search"
                >
                    <FaSearch className="icon-sm" />
                </button>
                <div className="header-search-dropdown">
                    <form onSubmit={handleSearchSubmit} className="search-form">
                        <div className="search-input-wrapper">
                            <input
                                type="text"
                                placeholder="Search..."
                                value={searchQuery}
                                onChange={(e) => setSearchQuery(e.target.value)}
                                className="search-input"
                            />
                            <button type="submit" className="search-submit">
                                <FaSearch className="icon-xs" />
                            </button>
                        </div>
                    </form>
                </div>
            </div>

            {/* Language Switcher */}
            <LanguageSwitcher />
            
            {/* User Menu */}
            <div className="header-user-menu">
                <button className="header-user-button">
                    {isAuthenticated && user ? (
                        <BaseAvatar
                            imageUrl={userPhoto}
                            userName={userName}
                            size="sm"
                        />
                    ) : (
                        <FaUser className="icon-sm" />
                    )}
                </button>
                <div className="header-user-dropdown">
                    <ul className="user-dropdown-list">
                        {authLinks.map((link, index) => (
                            <li key={link.url || link.action || index} className="user-dropdown-item">
                                <a
                                    href={link.url || '#'}
                                    className="user-dropdown-link"
                                    onClick={(e) => handleLinkClick(e, link)}
                                >
                                    {link.title}
                                </a>
                            </li>
                        ))}
                    </ul>
                </div>
            </div>
            
            {/* Mobile Menu Toggle */}
            <button 
                className={`header-menu-toggle ${isMenuOpen ? 'active' : ''}`}
                onClick={onMenuToggle}
                aria-label="Toggle navigation menu"
            >
                <FaBars className="icon-sm" />
            </button>
        </div>
    );
};

HeaderActions.propTypes = {
    onMenuToggle: PropTypes.func.isRequired,
    isMenuOpen: PropTypes.bool,
};

export default HeaderActions;