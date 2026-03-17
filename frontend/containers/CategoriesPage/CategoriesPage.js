import PropTypes from 'prop-types';
import PageBody from '../../components/Templates/PageBody'
import PageMain from '../../components/Templates/PageMain';
import { CardGrid } from '../../components/Composite';
import { DataCard } from '../../components/Molecules';

const CategoriesPage = ({ title, intro, articles = [] }) => (
  <PageMain>
  <PageBody title={title} intro={intro}>
    <CardGrid
      items={articles}
      columns={3}
      emptyMessage="No Categories Yet"
      emptyDescription="Check back soon!"
    >
      {(article) => (
        <DataCard
          key={article.slug}
          title={article.title}
          intro={article.intro}
          url={article.fullPath}
        />
      )}
    </CardGrid>
  </PageBody>
</PageMain>
);

CategoriesPage.propTypes = {
  title: PropTypes.string.isRequired,
  intro: PropTypes.string,
  articles: PropTypes.arrayOf(
    PropTypes.shape({
      title: PropTypes.string.isRequired,
      intro: PropTypes.string,
      slug: PropTypes.string.isRequired,
      fullPath: PropTypes.string,
    })
  ),
};

export default CategoriesPage;