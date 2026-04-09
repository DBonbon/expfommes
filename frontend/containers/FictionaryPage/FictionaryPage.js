import PropTypes from 'prop-types';
import PageBody from '../../components/Templates/PageBody'
import { StreamField } from '../../components/Utilities';

const FictionaryPage = ({ title, body = [] }) => (
  
  <PageBody title={title}>
    {body.length > 0 ? (
      <StreamField streamField={body} />
    ) : (
      <div className="text-body text-muted">No dictionary items found.</div>
    )}
  </PageBody>

);

FictionaryPage.propTypes = {
  title: PropTypes.string.isRequired,
  body: PropTypes.array,
};

export default FictionaryPage;