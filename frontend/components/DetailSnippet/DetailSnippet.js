// components/DetailSnippet/DetailSnippet.js
import React from 'react';
import PropTypes from 'prop-types';
import Link from 'next/link';

const DetailSnippet = ({ title, intro, slug, baseRoute }) => {
    return (
        <div className="card">  {/* Global card styling from globals.css */}
            <div className="card-header">
                <h4>{title}</h4>
                <p dangerouslySetInnerHTML={{ __html: intro }}></p>
            </div>
            <div className="card-footer">
                <Link href={`/${baseRoute}/${slug}`} className="hover:text-accent font-semibold">
                    View Details
                </Link>
            </div>
        </div>
    );
};

DetailSnippet.propTypes = {
    title: PropTypes.string.isRequired,
    intro: PropTypes.string,
    slug: PropTypes.string.isRequired,
    baseRoute: PropTypes.string.isRequired, // E.g., "games" or "products"
};

export default DetailSnippet;
