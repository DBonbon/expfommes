// components/Meta/Meta.js
import PropTypes from 'prop-types';

const Meta = ({
  startDate,
  releaseDate,
  technologies,
  status,
  developers,
  projectType,
  version
}) => {
 
  // Helper to format dates
  const formatDate = (dateString) => {
    if (!dateString) return null;
    return new Date(dateString).toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'short',
      day: 'numeric'
    });
  };

  // Helper to get project type display name
  const getProjectTypeDisplay = (type) => {
    const typeMap = {
      'app': 'Interactive Application',
      'game': 'Educational Game',
      'quiz': 'Interactive Quiz',
      'tool': 'Development Tool',
      'media': 'Interactive Media',
      'tutorial': 'Learning Tutorial',
      'api': 'API/Service',
      'experiment': 'Creative Experiment',
      'art': 'Artistic Project',
      'sport': 'Sport Project'
    };
    return typeMap[type] || type;
  };

  // Helper to get status display name
  const getStatusDisplay = (status) => {
    const statusMap = {
      'in_development': 'In Development',
      'released': 'Released',
      'archived': 'Archived'
    };
    return statusMap[status] || status;
  };

  return (
    <div className="meta-block grid grid-cols-2 md:grid-cols-4 gap-x-4 gap-y-2 text-sm">
      {projectType && (
        <div>
          <span className="font-bold">Type:</span> {getProjectTypeDisplay(projectType)}
        </div>
      )}
     
      {status && (
        <div>
          <span className="font-bold">Status:</span> {getStatusDisplay(status)}
        </div>
      )}
     
      {startDate && (
        <div>
          <span className="font-bold">Started:</span> {formatDate(startDate)}
        </div>
      )}
     
      {releaseDate && (
        <div>
          <span className="font-bold">Released:</span> {formatDate(releaseDate)}
        </div>
      )}

      {developers && developers.length > 0 && (
        <div>
          <span className="font-bold">Developers:</span> {developers.join(", ")}
        </div>
      )}
     
      {technologies && technologies.length > 0 && (
        <div>
          <span className="font-bold">Technologies:</span> {technologies.join(", ")}
        </div>
      )}
     
      {version && (
        <div>
          <span className="font-bold">Version:</span> {version}
        </div>
      )}
    </div>
  );
};

Meta.propTypes = {
  startDate: PropTypes.string,
  releaseDate: PropTypes.string,
  technologies: PropTypes.arrayOf(PropTypes.string),
  status: PropTypes.oneOf(['in_development', 'released', 'archived']),
  developers: PropTypes.arrayOf(PropTypes.string),
  projectType: PropTypes.oneOf([
    'app', 'game', 'quiz', 'tool', 'media',
    'tutorial', 'api', 'experiment', 'art', 'sport'
  ]),
  version: PropTypes.string,
};

Meta.defaultProps = {
  startDate: null,
  releaseDate: null,
  technologies: [],
  status: null,
  developers: [],
  projectType: null,
  version: null,
};

export default Meta;