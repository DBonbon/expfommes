import dynamic from 'next/dynamic';

export default {
    AboutPage: dynamic(() => import('./AboutPage')),
    ArticlePage: dynamic(() => import('./ArticlePage')),
    ArticleIndexPage: dynamic(() => import('./ArticleIndexPage')),
    AuthorPage: dynamic(() => import('./AuthorPage')),
    AuthorsPage: dynamic(() => import('./AuthorsPage')),
    BasePage: dynamic(() => import('./BasePage')),
    ContactPage: dynamic(() => import('./ContactPage')),
    CategoriesPage: dynamic(() => import('./CategoriesPage')),
    DevPage: dynamic(() => import('./DevPage')),
    DevIndexPage: dynamic(() => import('./DevIndexPage')),
    FendAppPage: dynamic(() => import('./FendAppPage')),
    FictionaryPage: dynamic(() => import('./FictionaryPage')),
    FictionaryIndexPage: dynamic(() => import('./FictionaryIndexPage')),
    HomePage: dynamic(() => import('./HomePage')),
    PlatformPage: dynamic(() => import('./PlatformPage')),  // Correct spelling
    NotFoundPage: dynamic(() => import('./NotFoundPage')),
    PasswordProtectedPage: dynamic(() => import('./PasswordProtectedPage')),
    PureHtmlPage: dynamic(() => import('./PureHtmlPage')),
    LoginPage: dynamic(() => import('./LoginPage')),
    RegisterPage: dynamic(() => import('./RegisterPage')),
    ProfilePage: dynamic(() => import('./ProfilePage')),
    PasswordResetPage: dynamic(() => import('./PasswordResetPage')),
    PasswordResetConfirmPage: dynamic(() => import('./PasswordResetConfirmPage')),
    EmailVerificationPage: dynamic(() => import('./EmailVerificationPage')),
    VerificationSentPage: dynamic(() => import('./VerificationSentPage')),
};
