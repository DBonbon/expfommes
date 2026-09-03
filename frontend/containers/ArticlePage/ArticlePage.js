import PropTypes from 'prop-types';
import PageBody from '../../components/Templates/PageBody'
import { StreamField } from '../../components/Utilities';

const ArticlePage = ({ title, intro, body = [] }) => (
  
  <PageBody title={title} intro={intro} variant="article">
    <StreamField streamField={body} />
  </PageBody>

);

ArticlePage.propTypes = {
  title: PropTypes.string.isRequired,
  intro: PropTypes.string,
  body: PropTypes.array,
};

export default ArticlePage;