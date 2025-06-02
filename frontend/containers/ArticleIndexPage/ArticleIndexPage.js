// import PropTypes from 'prop-types';
import { basePageWrap } from '../BasePage';
import s from './ArticleIndexPage.module.css';

const ArticleIndexPage = () => {
    return <div className={s.Root}>ArticleIndexPage</div>;
};

export default basePageWrap(ArticleIndexPage);
