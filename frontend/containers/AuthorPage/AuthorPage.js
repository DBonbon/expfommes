import PropTypes from 'prop-types';
import PageBody from '../../components/Templates/PageBody'
import PageMain from '../../components/Templates/PageMain';
import { UserCard, PageCard } from '../../components/Molecules';
import Link from 'next/link';

const stripHtml = (html) => {
  if (!html || typeof html !== 'string') return '';
  return html.replace(/<[^>]*>/g, '').replace(/\s+/g, ' ').trim();
};

const AuthorPage = ({ title, userInfo, articles = [] }) => {
  const latestArticle = articles[0] || null;
  const recentArticles = articles.slice(1, 5);
  const olderArticles = articles.slice(5);

  return (
    <PageMain>
  <PageBody>
      <UserCard
        user={{
          name: title,
          ...userInfo,
        }}
      />

      {articles.length > 0 ? (
        <div className="stack stack-loose">

          {/* Latest — single full-width card */}
          {latestArticle && (
            <PageCard
              title={latestArticle.title}
              intro={stripHtml(latestArticle.intro)}
              image={latestArticle.firstImage}
              href={latestArticle.url}
              author={latestArticle.author}
            />
          )}

          {/* Recent — 2-column grid */}
          {recentArticles.length > 0 && (
            <div className="grid-2">
              {recentArticles.map((article) => (
                <PageCard
                  key={article.id}
                  title={article.title}
                  intro={stripHtml(article.intro)}
                  image={article.firstImage}
                  href={article.url}
                  author={article.author}
                />
              ))}
            </div>
          )}

          {/* Older — simple list */}
          {olderArticles.length > 0 && (
            <div className="stack stack-normal">
              <div className="text-block-title">More Articles</div>
              <div className="stack stack-tight">
                {olderArticles.map((article) => (
                  <Link
                    key={article.id}
                    href={article.url}
                    className="author-page-simple-article"
                  >
                    <div className="text-item-title">{article.title}</div>
                    <div className="text-label text-muted">{article.author}</div>
                  </Link>
                ))}
              </div>
            </div>
          )}

        </div>
      ) : (
        <div className="text-body text-muted">No articles published yet.</div>
      )}
    </PageBody>
</PageMain>
  );
};

AuthorPage.propTypes = {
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
      author: PropTypes.string,
      firstImage: PropTypes.object,
      intro: PropTypes.string,
    })
  ),
};

export default AuthorPage;