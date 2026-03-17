// components/Layout.js
import React, { useEffect, useMemo, useState } from 'react';
import PropTypes from 'prop-types';
import PageContent from '../PageContent';
import { getNavigation } from "../../../api/navigation";

const Layout = ({
  title = '',
  intro = '',
  authorImage = null,
  children,

  // keep these optional so nothing breaks if not passed
  primaryPages = [],
  locales = [],
  componentProps = null,
}) => {
  const [navItems, setNavItems] = useState(null);

  // pick locale for nav request (best-effort)
  const localeCode =
    componentProps?.currentLocale?.language_code ||
    componentProps?.currentLocale?.languageCode ||
    componentProps?.currentLocale?.language ||
    'en';

  // ✅ fallback: show existing primaryPages immediately, replace when nav arrives
  const menuItems = useMemo(() => {
    return (navItems && Array.isArray(navItems) ? navItems : primaryPages) || [];
  }, [navItems, primaryPages]);

  useEffect(() => {
    let cancelled = false;

    (async () => {
      try {
        const data = await getNavigation(localeCode);
        if (!cancelled) setNavItems(data?.items || []);
      } catch (e) {
        // keep fallback menu (primaryPages) if nav fetch fails
        console.error('NAV fetch failed:', e);
        if (!cancelled) setNavItems(null);
      }
    })();

    return () => {
      cancelled = true;
    };
  }, [localeCode]);

  return (
    <div className="page">
      {/* If PageContent can accept nav props, pass them.
          If it ignores unknown props, this is safe.
          If it doesn't, remove the menuItems/locales props below. */}
      <PageContent
        title={title}
        intro={intro}
        authorImage={authorImage}
        primaryPages={menuItems}
        locales={locales}
        componentProps={componentProps}
      >
        {children}
      </PageContent>
    </div>
  );
};

Layout.propTypes = {
  title: PropTypes.string,
  intro: PropTypes.string,
  authorImage: PropTypes.shape({
    url: PropTypes.string,
    alt: PropTypes.string,
    width: PropTypes.number,
    height: PropTypes.number,
  }),
  children: PropTypes.node,

  // optional props (so existing usage still works)
  primaryPages: PropTypes.array,
  locales: PropTypes.array,
  componentProps: PropTypes.any,
};

export default Layout;