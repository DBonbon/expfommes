// components/Header.js - Complete clean header
import React, { useState } from 'react';
import PropTypes from 'prop-types';
import HeaderBrand from '../HeaderBrand';
import HeaderActions from '../HeaderActions';
import MobileMenu from '../MobileMenu';
import Navbar from '../Navbar';

const Header = ({ primaryPages = [], locales = [] }) => {
    const [isMobileMenuOpen, setIsMobileMenuOpen] = useState(false);

    const handleMenuToggle = () => {
        setIsMobileMenuOpen(!isMobileMenuOpen);
    };

    const handleMenuClose = () => {
        setIsMobileMenuOpen(false);
    };

    return (
        <>
            <header className="modern-header">
                <div className="container-app">
                    <div className="header-content">
                        <HeaderBrand />
                        
                        <div className="header-desktop-nav">
                            <Navbar primaryPages={primaryPages} />
                        </div>
                        
                        <HeaderActions
                            onMenuToggle={handleMenuToggle}
                            isMenuOpen={isMobileMenuOpen}
                        />
                    </div>
                </div>
            </header>

            <MobileMenu
                primaryPages={primaryPages}
                isOpen={isMobileMenuOpen}
                onClose={handleMenuClose}
            />
        </>
    );
};

Header.propTypes = {
    primaryPages: PropTypes.arrayOf(PropTypes.shape({
        id: PropTypes.number.isRequired,
        title: PropTypes.string.isRequired,
        url: PropTypes.string.isRequired,
        secondaryPages: PropTypes.array,
    })),
    locales: PropTypes.array,
};

export default Header;