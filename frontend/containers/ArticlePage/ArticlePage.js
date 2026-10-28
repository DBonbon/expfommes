import PropTypes from 'prop-types';
import PageBody from '../../components/Templates/PageBody'
import { StreamField } from '../../components/Utilities';

const ArticlePage = ({ pageKind, title, intro, body = [] }) => (
  
  <PageBody kind={pageKind} title={title} intro={intro}>
    <StreamField streamField={body} />
  </PageBody>

);

ArticlePage.propTypes = {
  pageKind: PropTypes.string,
  title: PropTypes.string.isRequired,
  intro: PropTypes.string,
  body: PropTypes.array,
};

export default ArticlePage;