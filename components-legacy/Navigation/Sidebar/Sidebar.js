// components/Sidebar/Sidebar.js
import React from 'react';
import PropTypes from 'prop-types';
import Link from 'next/link';

// SidebarItem handles rendering individual items and link paths
const SidebarItem = ({ item, baseRoute }) => (
    <Link key={item.slug} href={`/${baseRoute || item.type}/${item.slug}`} className="sidebar-button">
        {item.name}
    </Link>
);

SidebarItem.propTypes = {
    item: PropTypes.shape({
        name: PropTypes.string.isRequired,
        slug: PropTypes.string.isRequired,
        type: PropTypes.string,
    }).isRequired,
    baseRoute: PropTypes.string,
};

// Main Sidebar component
const Sidebar = ({ items = [], title = 'Browse Items', baseRoute = '' }) => {
    // Early return with fallback UI when items array is empty or missing
    if (!items || items.length === 0) {
        return (
            <aside className="sidebar">
                <h2 className="sidebar-title">{title}</h2>
                <p className="sidebar-empty">No menu items available</p>
            </aside>
        );
    }

    return (
        <aside className="sidebar">
            <h2 className="sidebar-title">{title}</h2>
            <nav className="sidebar-nav">
                {items.map((item) => (
                    <SidebarItem key={item.slug} item={item} baseRoute={baseRoute} />
                ))}
            </nav>
        </aside>
    );
};

Sidebar.propTypes = {
    items: PropTypes.arrayOf(PropTypes.shape({
        name: PropTypes.string.isRequired,
        slug: PropTypes.string.isRequired,
        type: PropTypes.string,
    })),
    title: PropTypes.string,
    baseRoute: PropTypes.string,
};

export default Sidebar;