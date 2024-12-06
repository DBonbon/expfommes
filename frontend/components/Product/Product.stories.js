/* global module */

import React from 'react';
import Product from './Product';
import data from './Product.data';

const ProductStory = {
    title: 'Components/Product',
    component: Product,
};
export default ProductStory;

export const ProductWithData = () => <Product {...data} />;
export const ProductWithoutData = () => <Product />;
