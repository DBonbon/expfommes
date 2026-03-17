// components/footer/footer.js
import React from 'react';
import PropTypes from 'prop-types';

const Footer = () => {
  return (
    <footer className="bg-accent p-lg border-t border-neutralDark/20">
      <div className="container-app">
        <div className="grid grid-cols-1 sm:grid-cols-3 gap-4 text-center">
          <div>
            <p className="text-neutralDark">© 2024 Fommes</p>
          </div>
          <div>
            <a href="/privacy" className="base-link">
              Privacy Policy
            </a>
          </div>
          <div>
            <a href="/terms" className="base-link">
              Terms of Service
            </a>
          </div>
        </div>
      </div>
    </footer>
  );
};

Footer.propTypes = {};

export default Footer;