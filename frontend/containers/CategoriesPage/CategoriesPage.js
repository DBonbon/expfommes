// CategoriesPage.js
import React from 'react';
import { basePageWrap } from '../BasePage';
import PageContent from '../../components/PageContent';
import Sidebar from '../../components/Sidebar/Sidebar';
import DetailSnippet from '../../components/DetailSnippet/DetailSnippet';
import PropTypes from 'prop-types';
import { useRouter } from 'next/router';
import Flag from 'react-world-flags';

const CategoriesPage = (props) => {
    const {
        seo,
        title,
        intro,
        products,
        articles,
        sidebarTitle,           // Already converted camelCase props
        sidebarCollapseBtn,
        sidebarExtendBtn,
    } = props;

    // Debug: Confirm that values are received correctly
    console.log('Props passed to Sidebar from CategoriesPage:', {
        sidebarTitle,
        sidebarCollapseBtn,
        sidebarExtendBtn,
    });

    // Get the current path from the router
    const router = useRouter();
    const baseUrl = router.asPath.replace(/\/$/, '');

    return (
        <PageContent title={title} intro={intro}>
            <Sidebar
                items={products}
                title={sidebarTitle}
                baseRoute={baseUrl}
                collapseBtnText={sidebarCollapseBtn}
                extendBtnText={sidebarExtendBtn}
            />

            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6 mt-8">
                <h2 className="text-2xl font-semibold mb-4">Available Games</h2>
                {articles.length > 0 ? (
                    articles.map((article) => (
                        <DetailSnippet
                            key={article.slug}
                            title={article.title}
                            intro={article.intro}
                            fullPath={article.fullPath}
                        />
                    ))
                ) : (
                    <p>No articles available in this language.</p>
                )}
            </div>
        </PageContent>
    );
};

// Prop validation to ensure correct structure
CategoriesPage.propTypes = {
    seo: PropTypes.shape({
        seoMetaRobots: PropTypes.shape({
            value: PropTypes.string,
        }),
    }),
    title: PropTypes.string.isRequired,
    intro: PropTypes.string,
    products: PropTypes.arrayOf(
        PropTypes.shape({
            name: PropTypes.string.isRequired,
            slug: PropTypes.string.isRequired,
        })
    ),
    articles: PropTypes.arrayOf(
        PropTypes.shape({
            title: PropTypes.string.isRequired,
            intro: PropTypes.string,
            slug: PropTypes.string.isRequired,
            seoOgUrl: PropTypes.string,
            fullPath: PropTypes.string,
        })
    ),
    sidebarTitle: PropTypes.string,
    sidebarCollapseBtn: PropTypes.string,
    sidebarExtendBtn: PropTypes.string,
};

export default basePageWrap(CategoriesPage);
