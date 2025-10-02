// containers/AuthorsPage/AuthorsPage.js
import React, { PureComponent } from 'react';
import PropTypes from 'prop-types';
import { basePageWrap } from '../BasePage';
import { PageContent } from '../../components/Layout';
import { UserInfoCard } from '../../components/Cards';
import Link from 'next/link';

class AuthorsPage extends PureComponent {
    static defaultProps = {
        seo: { seoMetaRobots: { value: '' } },
        title: '',
        intro: '',
        children: [],
    };

    static propTypes = {
        seo: PropTypes.shape({
            seoMetaRobots: PropTypes.shape({
                value: PropTypes.string,
            }),
        }),
        title: PropTypes.string.isRequired,
        intro: PropTypes.string,
        children: PropTypes.array,
    };

    render() {
        const { title, intro, children } = this.props;

        return (
            <PageContent title={title} intro={intro}>
                {children && children.length > 0 ? (
                    <div className="grid-3">
                        {children.map((author) => {
                            // Skip authors without userInfo
                            if (!author.userInfo) {
                                return null;
                            }

                            return (
                                <Link 
                                    key={author.id} 
                                    href={author.url}
                                    className="block no-underline"
                                >
                                    <UserInfoCard
                                        userInfo={author.userInfo}
                                        title={author.title}
                                        maxBioLength={140}
                                        showUsername={true}
                                        avatarSize="lg"
                                    />
                                </Link>
                            );
                        })}
                    </div>
                ) : (
                    <div className="empty">
                        <h2 className="empty-title">No Authors Yet</h2>
                        <p className="empty-text">Check back soon for author profiles!</p>
                    </div>
                )}
            </PageContent>
        );
    }
}

export default basePageWrap(AuthorsPage);