// CategoriesPage.js - Add this at the top after imports
import React from 'react';
import { basePageWrap } from '../BasePage';
import { PageContent } from '../../components/Layout';
import { DetailSnippet } from '../../components/Domain';
import PropTypes from 'prop-types';
import { useRouter } from 'next/router';

// Add debug logging:
console.log('CategoriesPage imports debug:', {
  basePageWrap,
  PageContent,
  DetailSnippet,  // This is likely undefined
  useRouter,
});

const CategoriesPage = (props) => {
    const {
        seo,
        title,
        intro,
        articles,
        // Removed products
    } = props;
    
    // Get the current path from the router
    const router = useRouter();
    const baseUrl = router.asPath.replace(/\/$/, '');
    
    return (
        <PageContent title={title} intro={intro}>
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6 mt-8">
                <h2 className="text-2xl font-semibold mb-4">Available Games</h2>
                {articles && articles.length > 0 ? (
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
    // Removed products PropType
    articles: PropTypes.arrayOf(
        PropTypes.shape({
            title: PropTypes.string.isRequired,
            intro: PropTypes.string,
            slug: PropTypes.string.isRequired,
            seoOgUrl: PropTypes.string,
            fullPath: PropTypes.string,
        })
    ),
    // Removed sidebar-related PropTypes
};

export default basePageWrap(CategoriesPage);