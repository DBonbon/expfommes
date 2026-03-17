// components/Navigation/MobileMenu/MobileMenu.js
import React, { useEffect, useState } from 'react';
import PropTypes from 'prop-types';
import { FaTimes, FaChevronRight, FaArrowLeft } from 'react-icons/fa';

const MobileMenu = ({ 
    primaryPages = [], 
    isOpen = false, 
    onClose 
}) => {
    const [activeSubmenu, setActiveSubmenu] = useState(null);

    // Close menu on escape key
    useEffect(() => {
        const handleKeyDown = (event) => {
            if (event.key === 'Escape' && isOpen) {
                if (activeSubmenu) {
                    setActiveSubmenu(null);
                } else {
                    onClose();
                }
            }
        };

        if (isOpen) {
            document.addEventListener('keydown', handleKeyDown);
            document.body.style.overflow = 'hidden';
        }

        return () => {
            document.removeEventListener('keydown', handleKeyDown);
            document.body.style.overflow = 'unset';
        };
    }, [isOpen, activeSubmenu, onClose]);

    // Reset submenu when menu closes
    useEffect(() => {
        if (!isOpen) {
            setActiveSubmenu(null);
        }
    }, [isOpen]);

    const handleOverlayClick = (e) => {
        if (e.target === e.currentTarget) {
            onClose();
        }
    };

    const handleSubmenuOpen = (pageId, e) => {
        e.preventDefault();
        e.stopPropagation();
        setActiveSubmenu(pageId);
    };

    const handleBackToMain = () => {
        setActiveSubmenu(null);
    };

    const currentSubmenuPage = activeSubmenu ? primaryPages.find(page => page.id === activeSubmenu) : null;

    return (
        <>
            {/* Overlay */}
            <div 
                className={`mobile-menu-overlay ${isOpen ? 'open' : ''}`}
                onClick={handleOverlayClick}
                onKeyDown={(e) => e.key === 'Enter' && handleOverlayClick(e)}
                role="button"
                tabIndex={isOpen ? 0 : -1}
                aria-label="Close menu"
            >
                {/* Menu Panel */}
                <div className={`mobile-menu ${isOpen ? 'open' : ''}`}>
                    {/* Menu Header */}
                    <div className="mobile-menu-header">
                        {activeSubmenu ? (
                            <>
                                <button 
                                    className="mobile-menu-back"
                                    onClick={handleBackToMain}
                                    aria-label="Back to main menu"
                                >
                                    <FaArrowLeft className="icon-sm" />
                                    <span>Back</span>
                                </button>
                                <button 
                                    className="mobile-menu-close"
                                    onClick={onClose}
                                    aria-label="Close menu"
                                >
                                    <FaTimes className="icon-md" />
                                </button>
                            </>
                        ) : (
                            <>
                                <span className="mobile-menu-title">Navigation</span>
                                <button 
                                    className="mobile-menu-close"
                                    onClick={onClose}
                                    aria-label="Close menu"
                                >
                                    <FaTimes className="icon-md" />
                                </button>
                            </>
                        )}
                    </div>

                    {/* Menu Content */}
                    <div className="mobile-menu-content">
                        {activeSubmenu ? (
                            /* Submenu View */
                            <nav className="mobile-nav">
                                <div className="mobile-nav-submenu-header">
                                    <h3 className="mobile-nav-submenu-title">
                                        {currentSubmenuPage?.title}
                                    </h3>
                                </div>
                                <ul className="mobile-nav-submenu-list">
                                    {/* Main page link */}
                                    <li className="mobile-nav-subitem">
                                        <a 
                                            href={currentSubmenuPage?.url} 
                                            className="mobile-nav-sublink mobile-nav-main-link"
                                            onClick={onClose}
                                        >
                                            View {currentSubmenuPage?.title}
                                        </a>
                                    </li>
                                    {/* Separator */}
                                    <li className="mobile-nav-separator"></li>
                                    {/* Secondary pages */}
                                    {currentSubmenuPage?.secondaryPages?.map((subPage) => (
                                        <li key={subPage.id} className="mobile-nav-subitem">
                                            <a 
                                                href={subPage.url} 
                                                className="mobile-nav-sublink"
                                                onClick={onClose}
                                            >
                                                {subPage.title}
                                            </a>
                                        </li>
                                    ))}
                                </ul>
                            </nav>
                        ) : (
                            /* Main Menu View */
                            <nav className="mobile-nav">
                                <ul className="mobile-nav-list">
                                    {primaryPages.map((page) => (
                                        <li key={page.id} className="mobile-nav-item">
                                            <div className="mobile-nav-item-row">
                                                <a 
                                                    href={page.url} 
                                                    className="mobile-nav-link"
                                                    onClick={onClose}
                                                >
                                                    {page.title}
                                                </a>
                                                {page.secondaryPages && page.secondaryPages.length > 0 && (
                                                    <button
                                                        className="mobile-nav-arrow"
                                                        onClick={(e) => handleSubmenuOpen(page.id, e)}
                                                        aria-label={`View ${page.title} submenu`}
                                                    >
                                                        <FaChevronRight className="icon-sm" />
                                                    </button>
                                                )}
                                            </div>
                                            {/* Separator line */}
                                            <div className="mobile-nav-separator"></div>
                                        </li>
                                    ))}
                                </ul>
                            </nav>
                        )}
                    </div>
                </div>
            </div>
        </>
    );
};

MobileMenu.propTypes = {
    primaryPages: PropTypes.arrayOf(PropTypes.shape({
        id: PropTypes.number.isRequired,
        title: PropTypes.string.isRequired,
        url: PropTypes.string.isRequired,
        secondaryPages: PropTypes.arrayOf(PropTypes.shape({
            id: PropTypes.number.isRequired,
            title: PropTypes.string.isRequired,
            url: PropTypes.string.isRequired,
        })),
    })),
    isOpen: PropTypes.bool.isRequired,
    onClose: PropTypes.func.isRequired,
};

export default MobileMenu;