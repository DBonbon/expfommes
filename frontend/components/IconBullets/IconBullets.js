import React from "react";
import PropTypes from "prop-types";
// Import all icon sets from react-icons
import * as Fa from "react-icons/fa"; // FontAwesome 5
import * as Fa6 from "react-icons/fa6"; // FontAwesome 6 
import * as Md from "react-icons/md"; // Material Design
import * as Ai from "react-icons/ai"; // Ant Design
import * as Hi from "react-icons/hi"; // Heroicons
import * as Hi2 from "react-icons/hi2"; // Heroicons v2

// Helper to convert kebab-case, snake_case or regular name to PascalCase with prefix
const formatIconName = (iconName, library) => {
  if (!iconName) return '';
  
  // Remove any existing prefix if present
  let cleanName = iconName.replace(/^(fa|md|ai|hi)-/i, '');
  
  // Convert kebab-case or snake_case to camelCase first
  const camelCase = cleanName.replace(/[-_]([a-z])/g, (_, letter) => letter.toUpperCase());
  
  // Then convert first character to uppercase for PascalCase
  const pascalCase = camelCase.charAt(0).toUpperCase() + camelCase.slice(1);
  
  // Add the appropriate prefix based on the library
  switch (library.toLowerCase()) {
    case 'fa': return `Fa${pascalCase}`;
    case 'fa6': return `Fa6${pascalCase}`;
    case 'md':
    case 'material': return `Md${pascalCase}`;
    case 'ai':
    case 'hero': return `AiOutline${pascalCase}`;
    case 'hi': return `Hi${pascalCase}`;
    case 'hi2': return `Hi2${pascalCase}`;
    default: return `Fa${pascalCase}`;
  }
};

// Get the appropriate icon library
const getIconLibrary = (library) => {
  switch (library.toLowerCase()) {
    case 'fa': return Fa;
    case 'fa6': return Fa6;
    case 'md':
    case 'material': return Md;
    case 'ai':
    case 'hero': return Ai;
    case 'hi': return Hi;
    case 'hi2': return Hi2;
    default: return Fa;
  }
};

// Dynamic Icon component
const DynamicIcon = ({ iconName, library }) => {
  if (!iconName || !library) {
    return <Ai.AiOutlineQuestionCircle className="w-6 h-6 text-gray-500" />;
  }

  try {
    // Get the correct icon library
    const IconLibrary = getIconLibrary(library);
    
    // Format the icon name according to react-icons conventions
    const formattedName = formatIconName(iconName, library);
    
    // Try to find the icon in the library
    const IconComponent = IconLibrary[formattedName];
    
    if (IconComponent) {
      // FIXED: Using the component directly as a variable, not with bracket notation
      return React.createElement(IconComponent, { className: "w-6 h-6 text-blue-500" });
    }
    
    // Try alternate forms if the primary format fails
    // For example, try both outline and filled versions for Ant Icons
    if (library.toLowerCase() === 'ai' || library.toLowerCase() === 'hero') {
      const alternateFormats = [
        `AiFill${iconName.charAt(0).toUpperCase() + iconName.slice(1).replace(/-([a-z])/g, (_, letter) => letter.toUpperCase())}`,
        `AiTwoTone${iconName.charAt(0).toUpperCase() + iconName.slice(1).replace(/-([a-z])/g, (_, letter) => letter.toUpperCase())}`
      ];
      
      for (const altFormat of alternateFormats) {
        const AltIconComponent = IconLibrary[altFormat];
        if (AltIconComponent) {
          // FIXED: Using React.createElement instead of JSX with bracket notation
          return React.createElement(AltIconComponent, { className: "w-6 h-6 text-blue-500" });
        }
      }
    }
    
    // If no icon found, return a question mark icon
    return <Ai.AiOutlineQuestionCircle className="w-6 h-6 text-gray-500" />;
  } catch (error) {
    console.error(`Error rendering icon: ${error.message}`);
    return <Ai.AiOutlineQuestionCircle className="w-6 h-6 text-gray-500" />;
  }
};

// IconBullet component
const IconBullet = ({ icon, heading, description }) => {
  // Support both naming conventions (snake_case and camelCase)
  const iconName = icon.icon_name || icon.iconName;
  const iconLibrary = icon.library;

  return (
    <div className="flex items-start p-4 mb-4 bg-white rounded-lg shadow-sm hover:shadow-md transition-shadow duration-300">
      <div className="flex-shrink-0 mr-4 p-3 bg-blue-50 rounded-full">
        <DynamicIcon iconName={iconName} library={iconLibrary} />
      </div>
      <div>
        <h3 className="text-lg font-semibold mb-2">{heading}</h3>
        {description && (
          <div 
            className="text-gray-600" 
            dangerouslySetInnerHTML={{ __html: description }}
          />
        )}
      </div>
    </div>
  );
};

// Main IconBullets component
const IconBullets = ({ value }) => {
  // Handle both naming conventions
  const bulletItems = value?.icon_bullets || value?.iconBullets;
  
  if (!bulletItems || !Array.isArray(bulletItems) || bulletItems.length === 0) {
    return null;
  }

  return (
    <div className="py-6 px-4">
      <div className="grid gap-6 md:grid-cols-2">
        {bulletItems.map((bullet, index) => {
          if (!bullet || !bullet.icon) {
            return null;
          }
          
          return (
            <IconBullet 
              key={index}
              icon={bullet.icon}
              heading={bullet.heading || 'Untitled'}
              description={bullet.description || ''}
            />
          );
        })}
      </div>
    </div>
  );
};

IconBullets.propTypes = {
  value: PropTypes.shape({
    icon_bullets: PropTypes.arrayOf(
      PropTypes.shape({
        icon: PropTypes.shape({
          icon_name: PropTypes.string,
          iconName: PropTypes.string,
          library: PropTypes.string.isRequired,
        }).isRequired,
        heading: PropTypes.string,
        description: PropTypes.string,
      })
    ),
    iconBullets: PropTypes.arrayOf(
      PropTypes.shape({
        icon: PropTypes.shape({
          icon_name: PropTypes.string,
          iconName: PropTypes.string,
          library: PropTypes.string.isRequired,
        }).isRequired,
        heading: PropTypes.string,
        description: PropTypes.string,
      })
    )
  })
};

export default IconBullets;