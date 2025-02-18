import React from 'react';
import PropTypes from 'prop-types';
import s from './Hero.module.css';
import logo from '../../public/image/logo.svg';

import i18n from '../../i18n';

const Hero = ({ title = '' }) => (
    <div className={s.Container}>
        <image
            className={s.Logo}
            src={logo.src}
            width={logo.width}
            heigh={logo.height}
        />
        <h1 className={s.Title}>
            <image
                src={'/image/white_circle.png'}
                alt="Logo"
                className={s.TitleIcon}
            />
            {title}
        </h1>
        <p className={s.Preamble}>{i18n.t('helloWorld')}</p>
    </div>
);

Hero.propTypes = {
    title: PropTypes.string.isRequired,
};

export default Hero;
