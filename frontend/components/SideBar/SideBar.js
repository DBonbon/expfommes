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
const Sidebar = ({ items, title, baseRoute }) => {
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
            name: PropTypes.string.isRequired, // Display name of the item
            slug: PropTypes.string.isRequired, // URL slug for linking to the detail page
            type: PropTypes.string, // Optional type to construct URL (e.g., "products", "categories")
        })
    ).isRequired,
    title: PropTypes.string,
    baseRoute: PropTypes.string, // Base route for consistent routing if `type` is not provided
};

Sidebar.defaultProps = {
    title: 'Browse Items',
    baseRoute: '', // No default base route so it falls back on item.type if available
};

export default Sidebar;
