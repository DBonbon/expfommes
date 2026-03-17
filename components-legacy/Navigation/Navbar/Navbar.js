//components/Navbar/Navbar.js
import React, { useState } from 'react';
import PropTypes from 'prop-types';

const Navbar = ({ primaryPages = [] }) => {
    
    console.log("NAVBAR COMPONENT LOADED");
    console.log('NAV_DEBUG_NAVBAR:', primaryPages);

    const [activePage, setActivePage] = useState(null);

    return (
        <nav className="navbar">
            <ul className="navbar-nav">
                {primaryPages.map((page) => (
                    <li
                        key={page.url}
                        className={`navbar-item ${activePage === page.id ? 'navbar-item-active' : ''}`}
                        onClick={() => setActivePage(page.id)}
                    >
                        <a href={page.url} className="navbar-link">
                            {page.title}
                        </a>
                        {/* Secondary pages dropdown */}
                        {page.secondaryPages && page.secondaryPages.length > 0 && (
                            <ul className="navbar-dropdown">
                                {page.secondaryPages.map((subPage) => (
                                    <li key={subPage.url} className="navbar-dropdown-item">
                                        <a href={subPage.url} className="navbar-dropdown-link">
                                            {subPage.title}
                                        </a>
                                    </li>
                                ))}
                            </ul>
                        )}
                    </li>
                ))}
            </ul>
        </nav>
    );
};

Navbar.propTypes = {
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
};

export default Navbar;