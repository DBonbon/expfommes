// components/Navigation/HeaderSearch/HeaderSearch.js
import React, { useState } from 'react';
import PropTypes from 'prop-types';
import { FaSearch } from 'react-icons/fa';

const HeaderSearch = ({ className = '' }) => {
    const [searchQuery, setSearchQuery] = useState('');

    const handleSearch = (e) => {
        e.preventDefault();
        if (searchQuery.trim()) {
            // For now, redirect to a search page or handle search
            window.location.href = `/search?q=${encodeURIComponent(searchQuery)}`;
        }
    };

    return (
        <div className={`header-search ${className}`}>
            <form onSubmit={handleSearch} className="search-form">
                <div className="search-input-wrapper">
                    <input
                        type="text"
                        placeholder="Search..."
                        value={searchQuery}
                        onChange={(e) => setSearchQuery(e.target.value)}
                        className="search-input"
                    />
                    <button type="submit" className="search-button">
                        <FaSearch className="icon-sm" />
                    </button>
                </div>
            </form>
        </div>
    );
};

HeaderSearch.propTypes = {
    className: PropTypes.string,
};

export default HeaderSearch;