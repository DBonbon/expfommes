// import PropTypes from 'prop-types';
import React, { useEffect, useState } from 'react';
import PropTypes from 'prop-types';
import Link from 'next/link';
import s from './Product.module.css';

const Product = ({ name, slug }) => {
    // Only render the link after verifying that slug is defined
    const [isReady, setIsReady] = useState(false);

    useEffect(() => {
        if (slug) {
            setIsReady(true);
        }
    }, [slug]);

    if (!isReady) return null;

    return (
        <Link href={`/products/${slug}`} prefetch={false} passHref> {/* prefetch={false} added */}
            <a className={s.Button}>
                <div className={s.Content}>
                    <h2 className={s.Name}>{name}</h2>
                </div>
            </a>
        </Link>
    );
};

Product.propTypes = {
    name: PropTypes.string.isRequired,
    slug: PropTypes.string.isRequired,
};

Product.defaultProps = {};

export default Product;
