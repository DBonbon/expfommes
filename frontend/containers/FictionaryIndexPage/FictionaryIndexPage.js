// containers/FictionaryIndexPage/FictionaryIndexPage.js


// containers/FictionaryIndexPage/FictionaryIndexPage.js
import React from "react";
import PropTypes from "prop-types";
import { PageContent } from '../../components/Layout';
import { StreamField } from '../../components/Content';
import { basePageWrap } from '../BasePage';

const FictionaryIndexPage = (props) => {
  const { title, intro, body = [], children = [] } = props;
  
  console.log("FictionaryIndexPage props:", props);
  console.log("Body data:", body);

  return (
    <PageContent title={title} intro={intro}>     
      {/* Display the body StreamField content */}
      {Array.isArray(body) && body.length > 0 && (
        <div className="content-block">
          <StreamField streamField={body} />
        </div>
      )}
      
      {/* Display child pages if available */}
      {Array.isArray(children) && children.length > 0 && (
        <div className="list-block">
          <h2 className="title-2">Fictionary Entries</h2>
          <div className="grid-index">
            {children.map((child) => (
              <a 
                key={child.id} 
                href={child.url} 
                className="fictionary-card"
              >
                <h3 className="fictionary-card-title">{child.title}</h3>
              </a>
            ))}
          </div>
        </div>
      )}
    </PageContent>
  );
};

FictionaryIndexPage.propTypes = {
  title: PropTypes.string,
  intro: PropTypes.string,
  body: PropTypes.array,
  children: PropTypes.array,
};

export default basePageWrap(FictionaryIndexPage);
