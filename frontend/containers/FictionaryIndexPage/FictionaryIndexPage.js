import PropTypes from 'prop-types';
import PageBody from '../../components/Templates/PageBody'
import PageMain from '../../components/Templates/PageMain';
import { StreamField } from '../../components/Utilities';
import { CardGrid } from '../../components/Composite';
import { DataCard } from '../../components/Molecules';

const FictionaryIndexPage = ({ title, intro, body = [], children = [] }) => (
  <PageMain>
  <PageBody title={title} intro={intro}>
    {body.length > 0 && (
      <StreamField streamField={body} />
    )}
    <CardGrid
      items={children}
      columns={3}
      emptyMessage="No Entries Yet"
      emptyDescription="Check back soon for fictionary entries!"
    >
      {(entry) => (
        <DataCard
          key={entry.id}
          title={entry.title}
          subtitle={entry.subtitle}
          intro={entry.intro}
          url={entry.url}
        />
      )}
    </CardGrid>
  </PageBody>
</PageMain>
);

FictionaryIndexPage.propTypes = {
  title: PropTypes.string,
  intro: PropTypes.string,
  body: PropTypes.array,
  children: PropTypes.array,
};

export default FictionaryIndexPage;