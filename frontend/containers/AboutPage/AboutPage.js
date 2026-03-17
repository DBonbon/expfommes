import PropTypes from 'prop-types';
import PageBody from '../../components/Templates/PageBody'
import PageMain from '../../components/Templates/PageMain';
import { StreamField } from '../../components/Utilities';

const AboutPage = ({ title, intro, image, body = [] }) => (
  <PageMain>
  <PageBody title={title} intro={intro} image={image}>
    <StreamField streamField={body} />
  </PageBody>
</PageMain>
);

AboutPage.propTypes = {
  title: PropTypes.string.isRequired,
  intro: PropTypes.string,
  image: PropTypes.oneOfType([PropTypes.string, PropTypes.object]),
  body: PropTypes.array,
};

export default AboutPage;