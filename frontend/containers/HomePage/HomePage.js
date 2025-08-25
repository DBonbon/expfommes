// containers/HomePage/HomePage.js
import React from "react";
import PropTypes from "prop-types";
import { PageContent } from '../../components/Layout';
import { StreamField } from '../../components/Content';

const HomePage = (props) => {
  const { title, body = [], sections = [] } = props; // ⬅️ add sections here

  return (
    <PageContent>{/*remove title only for homepage, before:PageContent title={title}*/}
      
      {/* Homepage layout blocks */}
      {Array.isArray(sections) && sections.length > 0 && (
        <StreamField streamField={sections} />
      )}

      {/* Long-form body */}
      {Array.isArray(body) && body.length > 0 && (
        <StreamField streamField={body} />
      )}
    </PageContent>
  );
};

HomePage.propTypes = {
  title: PropTypes.string,
  body: PropTypes.array,
  sections: PropTypes.array, // ⬅️ add this
};

export default HomePage;
