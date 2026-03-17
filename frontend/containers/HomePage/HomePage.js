import PropTypes from 'prop-types';
import PageBody from '../../components/Templates/PageBody'
import PageMain from '../../components/Templates/PageMain';
import { StreamField } from '../../components/Utilities';

const HomePage = ({ body = [], sections = [] }) => (
  <PageMain>
  <PageBody>
    {sections.length > 0 && (
      <StreamField streamField={sections} pageType="homepage" />
    )}
    {body.length > 0 && (
      <StreamField streamField={body} pageType="homepage" />
    )}
  </PageBody>
</PageMain>
);

HomePage.propTypes = {
  body: PropTypes.array,
  sections: PropTypes.array,
};

export default HomePage;