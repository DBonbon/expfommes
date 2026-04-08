import PropTypes from 'prop-types';
import PageBody from '../../components/Templates/PageBody'
import { StreamField } from '../../components/Utilities';

const AboutPage = ({ title, intro, image, body = [] }) => (
  
  <PageBody title={title} intro={intro} image={image}>
    <StreamField streamField={body} />
  </PageBody>

);

AboutPage.propTypes = {
  title: PropTypes.string.isRequired,
  intro: PropTypes.string,
  image: PropTypes.oneOfType([PropTypes.string, PropTypes.object]),
  body: PropTypes.array,
};

export default AboutPage;