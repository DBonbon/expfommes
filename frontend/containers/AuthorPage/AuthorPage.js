// containers/AuthorPage/AuthorPage.js
import React, { PureComponent } from 'react';
import PropTypes from 'prop-types';
import { basePageWrap } from '../BasePage';
import { PageContent } from '../../components/Layout';
import { UserInfoCard } from '../../components/Cards';
import PageIndexCard from '../../components/Cards/PageIndexCard';

class AuthorPage extends PureComponent {
    static defaultProps = {
        title: '',
        userInfo: null,
        articles: [],
        children: [],
    };

    static propTypes = {
        title: PropTypes.string.isRequired,
        userInfo: PropTypes.shape({
            username: PropTypes.string,
            displayName: PropTypes.string,
            firstName: PropTypes.string,
            lastName: PropTypes.string,
            additionalInformation: PropTypes.string,
            photo: PropTypes.string,
        }),
        articles: PropTypes.arrayOf(
            PropTypes.shape({
                id: PropTypes.number.isRequired,
                title: PropTypes.string.isRequired,
                url: PropTypes.string.isRequired,
                fullUrl: PropTypes.string.isRequired,
                author: PropTypes.string,
                firstImage: PropTypes.object,
                intro: PropTypes.string,
            })
        ),
        children: PropTypes.array,
    };

    stripHtml = (html) => {
        if (!html || typeof html !== 'string') return '';
        return html.replace(/<[^>]*>/g, '').replace(/\s+/g, ' ').trim();
    };

    render() {
        const { userInfo, articles } = this.props;

        // Split articles into sections
        const latestArticle = articles.length > 0 ? articles[0] : null;
        const recentArticles = articles.slice(1, 5); // Articles 2-5
        const olderArticles = articles.slice(5); // Articles 6+

        return (
            <PageContent>
                <UserInfoCard userInfo={userInfo} />

                {/* Articles Section */}
                {articles.length > 0 && (
                    <div className="content-block">
                        <h2 className="display-2 mb-xl">Articles</h2>

                        {/* Latest Article - Full Width Hero */}
                        {latestArticle && (
                            <div className="mb-2xl">
                                <PageIndexCard 
                                    article={{
                                        ...latestArticle,
                                        intro: this.stripHtml(latestArticle.intro)
                                    }}
                                />
                            </div>
                        )}

                        {/* Recent Articles - Grid */}
                        {recentArticles.length > 0 && (
                            <div className="grid-2 mb-2xl">
                                {recentArticles.map((article) => (
                                    <PageIndexCard
                                        key={article.id}
                                        article={{
                                            ...article,
                                            intro: this.stripHtml(article.intro)
                                        }}
                                    />
                                ))}
                            </div>
                        )}

                        {/* Older Articles - Simple List */}
                        {olderArticles.length > 0 && (
                            <div className="author-page-older-articles">
                                <h3 className="title-2 mb-md">More Articles</h3>
                                <div className="author-page-simple-list">
                                    {olderArticles.map((article) => (
                                        <a 
                                            key={article.id} 
                                            href={article.url}
                                            className="author-page-simple-article"
                                        >
                                            <span className="author-page-simple-article-title">
                                                {article.title}
                                            </span>
                                            <span className="author-page-simple-article-author">
                                                {article.author}
                                            </span>
                                        </a>
                                    ))}
                                </div>
                            </div>
                        )}
                    </div>
                )}

                {articles.length === 0 && (
                    <div className="text-center py-2xl">
                        <p className="title-3 text-neutralMedium">No articles published yet</p>
                    </div>
                )}
            </PageContent>
        );
    }
}

export default basePageWrap(AuthorPage);