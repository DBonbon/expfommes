// containers/HomePage/HomePage.js
import React from "react";
import PropTypes from "prop-types";
import PageContent from "../../components/PageContent";
import Hero from "../../components/Hero";
import StreamField from "../../components/StreamField";

const HomePage = (props) => {
  const { title, body = [], sections = [] } = props; // ⬅️ add sections here

  return (
    <PageContent title={title}>
      {/* Pass Hero as a child to PageContent */}
      <Hero title={title} />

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
