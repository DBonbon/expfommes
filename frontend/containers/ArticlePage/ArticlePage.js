import PropTypes from 'prop-types';
import PageBody from '../../components/Templates/PageBody'
import PageMain from '../../components/Templates/PageMain';
import { StreamField } from '../../components/Utilities';

const ArticlePage = ({ title, intro, body = [] }) => (
  <PageMain>
  <PageBody title={title} intro={intro}>
    <StreamField streamField={body} />
  </PageBody>
</PageMain>
);

ArticlePage.propTypes = {
  title: PropTypes.string.isRequired,
  intro: PropTypes.string,
  body: PropTypes.array,
};

export default ArticlePage;