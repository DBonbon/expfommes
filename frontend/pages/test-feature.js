// pages/nav-test.js
import { useEffect, useState } from 'react';
import { getNavigation } from '../api/navigation';

export default function NavTest() {
  const [nav, setNav] = useState(null);

  useEffect(() => {
    getNavigation('en')
      .then(setNav)
      .catch(console.error);
  }, []);

  return (
    <pre>
      {JSON.stringify(nav, null, 2)}
    </pre>
  );
}