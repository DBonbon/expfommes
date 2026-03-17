// components/PageIntro/index.js
import PropTypes from 'prop-types';
import { RawHtml } from '../../Content';

const PageIntro = ({ intro = '' }) => {
  return (
    <div className="page-intro">
      <RawHtml html={intro} />
    </div>
  );
};

PageIntro.propTypes = { intro: PropTypes.string };

export default PageIntro;
