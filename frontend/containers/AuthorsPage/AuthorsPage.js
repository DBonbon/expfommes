import PropTypes from 'prop-types';
import PageBody from '../../components/Templates/PageBody'
import PageMain from '../../components/Templates/PageMain';
import { CardGrid } from '../../components/Composite';
import { UserCard } from '../../components/Molecules';

const AuthorsPage = ({ title = '', intro = '', children = [] }) => (
  <PageMain>
  <PageBody title={title} intro={intro}>
    <CardGrid
      items={children.filter(author => author.userInfo)}
      columns={3}
      emptyMessage="No Authors Yet"
      emptyDescription="Check back soon for author profiles!"
    >
      {(author) => (
        <UserCard
          key={author.id}
          user={{
            name: author.title,
            ...author.userInfo,
          }}
        />
      )}
    </CardGrid>
  </PageBody>
</PageMain>
);

AuthorsPage.propTypes = {
  title: PropTypes.string,
  intro: PropTypes.string,
  children: PropTypes.array,
};

export default AuthorsPage;