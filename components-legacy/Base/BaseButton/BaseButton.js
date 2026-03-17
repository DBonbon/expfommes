// components/BaseButton/index.js
import PropTypes from 'prop-types';
import clsx from 'clsx';

const stylesByVariant = {
  gradient: 'btn',         // your gradient default
  solid: 'btn-solid',
  outline: 'btn-outline',
  ghost: 'btn-ghost',
};

const sizes = {
  sm: 'btn-sm',
  md: '',                  // default
  lg: 'btn-lg',
};

const BaseButton = ({ children, onClick = () => {}, as = 'button', variant = 'gradient', size = 'md', className = '', ...rest }) => {
  const Comp = as;
  return (
    <Comp
      onClick={onClick}
      className={clsx(stylesByVariant[variant] || stylesByVariant.gradient, sizes[size], className)}
      {...rest}
    >
      {children}
    </Comp>
  );
};

BaseButton.propTypes = {
  children: PropTypes.node.isRequired,
  onClick: PropTypes.func,
  as: PropTypes.oneOfType([PropTypes.string, PropTypes.elementType]), // 'button', 'a', Link, etc.
  variant: PropTypes.oneOf(['gradient', 'solid', 'outline', 'ghost']),
  size: PropTypes.oneOf(['sm', 'md', 'lg']),
  className: PropTypes.string,
};

export default BaseButton;