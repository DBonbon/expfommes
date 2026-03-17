// components/Navigation/HeaderBrand/HeaderBrand.js
import React from 'react';
import PropTypes from 'prop-types';

const HeaderBrand = ({ className = '' }) => {
    return (
        <div className={`header-brand ${className}`}>
            <a href="/" className="header-brand-link">
                <img 
                    src="/img/fommeslogo-50.png" 
                    alt="Fommes Logo" 
                    className="header-logo"
                    width="50"
                    height="50"
                />
                <span className="header-brand-text">Fommes</span>
            </a>
        </div>
    );
};

HeaderBrand.propTypes = {
    className: PropTypes.string,
};

export default HeaderBrand;