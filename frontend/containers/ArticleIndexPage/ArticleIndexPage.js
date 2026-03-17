// pages/ArticleIndexPage.js
import PropTypes from 'prop-types';

import PageBody from '../../components/Templates/PageBody'
import PageMain from '../../components/Templates/PageMain';
import { CardGrid } from '../../components/Composite';  // ← CardGrid
import { PageCard } from '../../components/Molecules';  // ← PageCard

const ArticleIndexPage = (props) => {  
  const { title, intro, articles = [] } = props;
  
  return (
    <PageMain>
  <PageBody title={title} intro={intro}>
      <CardGrid 
        items={articles}
        columns={3}
        gap="normal"
        emptyMessage="No Articles Available"
      >
        {(article) => (
          <PageCard 
            key={article.id}
            title={article.title}
            intro={article.intro}
            author={article.author}
            date={article.date}
            image={article.firstImage}
            href={article.url}
          />
        )}
      </CardGrid>
    </PageBody>
</PageMain>
  );
};

ArticleIndexPage.propTypes = {
  title: PropTypes.string.isRequired,
  intro: PropTypes.string,
  articles: PropTypes.arrayOf(
    PropTypes.shape({
      id: PropTypes.number.isRequired,
      title: PropTypes.string.isRequired,
      url: PropTypes.string.isRequired,
      author: PropTypes.string,
      date: PropTypes.string,
      intro: PropTypes.string,
      firstImage: PropTypes.object,
    })
  ),
};

export default ArticleIndexPage;