// ./pages/[...path].js - DIAGNOSTIC VERSION
import querystring from 'querystring';
import {
  getPage,
  getRedirect,
  WagtailApiResponseError
} from '../api/wagtail';
import { PageContextProvider } from '../api/PageContext';
import LazyContainers from '../containers/LazyContainers';
import { Layout } from '../components/Templates';
import BasePage from '../containers/BasePage/BasePage';

const isProd = process.env.NODE_ENV === 'production';

export default function CatchAllPage({ 
    componentName, 
    componentProps, 
}) {
    const Component = LazyContainers[componentName];
    console.log('🔍 componentName:', componentName);
    console.log('🔍 Component resolved:', Component);

    
    // Use the correct data structure

    if (!Component) {
        return <h1>Component {componentName} not found</h1>;
    }

    return (
            <Layout
              componentProps={componentProps}
            >
              <BasePage
                seo={componentProps?.seo}
                wagtailUserbar={componentProps?.wagtailUserbar}
              >
                <Component {...componentProps} />
              </BasePage>
            </Layout>
    );
}

export async function getStaticProps({ params }) {
  let pathArray = params?.path || [];
  let path = pathArray.length === 0 ? '/' : pathArray.join('/');

  try {
    const {
      json: { componentName, componentProps, redirect }
    } = await getPage(path, {}, {
      headers: {
        // ⚠️ cookies & host REMOVED — static pages must be user-agnostic
      }
    });
    console.log('🔍 componentName:', componentName);
    console.log('🔍 componentProps.sections:', componentProps?.sections);
    console.log('🔍 componentProps.body:', componentProps?.body);
    if (redirect) {
      return {
        redirect: {
          destination: redirect.destination,
          permanent: redirect.isPermanent
        },
        revalidate: 300
      };
    }

    return {
      props: {
        componentName,
        componentProps,
        layoutConfig: componentProps?.layoutConfig || null,
      },
      revalidate: 300
    };

  } catch (err) {
    if (!(err instanceof WagtailApiResponseError)) {
      console.error('Error fetching page:', err);
      throw err;
    }

    return {
      notFound: true,
      revalidate: 300
    };
  }
}

export async function getStaticPaths() {
  return {
    paths: [],
    fallback: 'blocking',
  };
}

/*
export async function getServerSideProps({ req, params, res }) {
  console.log('=== DEBUG INFO ===');
  console.log('params:', params);
  console.log('req.url:', req.url);
  console.log('req.headers.host:', req.headers.host);
  console.log('==================');
  
  let path = params?.path || [];
  path = path.join('/');

  const { host } = req.headers;
  let queryParams = new URL(req.url, `https://${host}`).search;
  if (queryParams.indexOf('?') === 0) {
    queryParams = queryParams.substr(1);
  }
  queryParams = querystring.parse(queryParams);

  let primaryPages = [];
  let locales = [];

  try {
    primaryPages = await getPrimaryPages();

    for (const primaryPage of primaryPages) {
      if (primaryPage.url) {
        try {
          const secondaryPages = await getSecondaryPages(primaryPage.url);
          primaryPage.secondaryPages = secondaryPages;
        } catch (err) {
          console.error(
            `Error fetching secondary pages for ${primaryPage.url}:`,
            err
          );
        }
      }
    }
  } catch (err) {
    console.error('Error fetching primary pages:', err);
  }

  try {
    locales = await getLocales();
  } catch (err) {
    console.error('Error fetching locales:', err);
  }

  try {
    const {
      json: { componentName, componentProps, redirect, customResponse },
      headers
    } = await getPage(path, queryParams, {
      headers: {
        cookie: req.headers.cookie,
        host
      }
    });

    const cookies = headers.get('set-cookie');
    if (cookies) {
      res.setHeader('Set-Cookie', cookies);
    }

    if (customResponse) {
      const { body, body64, contentType } = customResponse;
      res.setHeader('Content-Type', contentType);
      res.statusCode = 200;
      res.write(body64 ? Buffer.from(body64, 'base64') : body);
      res.end();
      return { props: {} };
    }

    if (redirect) {
      const { destination, isPermanent } = redirect;
      return {
        redirect: {
          destination,
          permanent: isPermanent
        }
      };
    }

    return {
      props: {
        componentName,
        componentProps,
        primaryPages,
        locales
      }
    };
  } catch (err) {
    if (!(err instanceof WagtailApiResponseError)) {
      console.error('Error fetching page:', err);
      throw err;
    }
    return { props: {} };
  }
}
*/

// For SSG
/*
export async function getStaticProps({ params, preview, previewData }) {
    params = params || {};
    let path = params.path || [];
    path = path.join("/");

    const { json: pageData } = await getPage(path);
    return { props: pageData }
}

export async function getStaticPaths() {
    const { json: data } = await getAllPages();

    let htmlUrls = data.items.map(x => x.relativeUrl);
    htmlUrls = htmlUrls.filter(x => x);
    htmlUrls = htmlUrls.map(x => x.split("/"));
    htmlUrls = htmlUrls.map(x => x.filter(y => y))
    htmlUrls = htmlUrls.filter(x => x.length)

    const paths = htmlUrls.map(x => (
        { params: { path: x } }
    ));

    return {
        paths: paths,
        fallback: false,
    };
}
*/