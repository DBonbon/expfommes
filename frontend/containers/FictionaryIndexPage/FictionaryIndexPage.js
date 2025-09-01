// containers/FictionaryIndexPage/FictionaryIndexPage.js
import React from "react";
import PropTypes from "prop-types";
import { PageContent } from '../../components/Layout';
import { StreamField } from '../../components/Content';
import { basePageWrap } from '../BasePage';
import s from './FictionaryIndexPage.module.css';

const FictionaryIndexPage = (props) => {
  const { title, intro, body = [], children = [] } = props;
  
  console.log("FictionaryIndexPage props:", props);
  console.log("Body data:", body);

  return (
    <PageContent title={title} intro={intro}>     
      {/* Display the body StreamField content */}
      {Array.isArray(body) && body.length > 0 && (
        <div className={s.fictionaryIndexContainer}>
          <StreamField streamField={body} />
        </div>
      )}
      
      {/* Display child pages if available */}
      {Array.isArray(children) && children.length > 0 && (
        <div className="mt-8">
          <h2 className="text-2xl font-semibold mb-4">Fictionary Entries</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            {children.map((child) => (
              <a 
                key={child.id} 
                href={child.url} 
                className="block p-4 border rounded-md hover:shadow-md transition-shadow"
              >
                <h3 className="text-lg font-medium">{child.title}</h3>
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
