import PropTypes from 'prop-types';
import PageBody from '../../components/Templates/PageBody'
import { StreamField } from '../../components/Utilities';

const HomePage = ({ pageKind, body = [], sections = [] }) => (
  
  <PageBody kind={pageKind}>
    {sections.length > 0 && (
      <StreamField streamField={sections} pageType="homepage" />
    )}
    {body.length > 0 && (
      <StreamField streamField={body} pageType="homepage" />
    )}
  </PageBody>

);

HomePage.propTypes = {
  pageKind: PropTypes.string,
  body: PropTypes.array,
  sections: PropTypes.array,
};

export default HomePage;