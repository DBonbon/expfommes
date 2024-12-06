import dynamic from 'next/dynamic';

export default {
    AboutPage: dynamic(() => import('./AboutPage')),
    ArticlePage: dynamic(() => import('./ArticlePage')),
    ArticleIndexPage: dynamic(() => import('./ArticlePage')),
    AuthorPage: dynamic(() => import('./AuthorPage')),
    AuthorsPage: dynamic(() => import('./AuthorsPage')),
    BasePage: dynamic(() => import('./BasePage')),
    ContactPage: dynamic(() => import('./ContactPage')),
    CategoriesPage: dynamic(() => import('./CategoriesPage')),
    FictionaryPage: dynamic(() => import('./FictionaryPage')),
    FictionaryIndexPage: dynamic(() => import('./FictionaryIndexPage')),
    HomePage: dynamic(() => import('./HomePage')),
    NotFoundPage: dynamic(() => import('./NotFoundPage')),
    PasswordProtectedPage: dynamic(() => import('./PasswordProtectedPage')),
    PureHtmlPage: dynamic(() => import('./PureHtmlPage')),
};
