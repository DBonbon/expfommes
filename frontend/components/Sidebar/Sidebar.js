// components/Sidebar/Sidebar.js
import React from 'react';
import PropTypes from 'prop-types';
import Link from 'next/link';
import s from './Sidebar.module.css';

// SidebarItem handles rendering individual items and link paths
const SidebarItem = ({ item, baseRoute }) => (
    <Link key={item.slug} href={`/${baseRoute || item.type}/${item.slug}`} className={s.SidebarButton}>
        {item.name}
    </Link>
);

SidebarItem.propTypes = {
    item: PropTypes.shape({
        name: PropTypes.string.isRequired,
        slug: PropTypes.string.isRequired,
        type: PropTypes.string, // Optional, as baseRoute can be used instead
    }).isRequired,
    baseRoute: PropTypes.string,
};

// Main Sidebar component
const Sidebar = ({ items = [], title = 'Browse Items', baseRoute = '' }) => {
    // Early return with fallback UI when items array is empty or missing
    if (!items || items.length === 0) {
        return (
            <aside className={s.Sidebar}>
                <h2 className={s.Title}>{title}</h2>
                <p className={s.EmptyMessage}>No menu items available</p>
            </aside>
        );
    }

    return (
        <aside className={s.Sidebar}>
            <h2 className={s.Title}>{title}</h2>
            <nav className={s.Nav}>
                {items.map((item) => (
                    <SidebarItem key={item.slug} item={item} baseRoute={baseRoute} />
                ))}
            </nav>
        </aside>
    );
};

Sidebar.propTypes = {
    items: PropTypes.arrayOf(
        PropTypes.shape({
            name: PropTypes.string.isRequired,
            slug: PropTypes.string.isRequired,
            type: PropTypes.string,
        })
    ),
    title: PropTypes.string,
    baseRoute: PropTypes.string,
};

export default Sidebar;