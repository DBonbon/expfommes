// ./containers/RegisterPage/RegisterPage.js
import React, { PureComponent } from 'react';
import PropTypes from 'prop-types';
import { basePageWrap } from '../BasePage';
import Link from 'next/link';
import styles from './RegisterPage.module.css';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8081';

class RegisterPage extends PureComponent {
  static defaultProps = {
    title: 'Register',
    csrfToken: '',
  };

  static propTypes = {
    title: PropTypes.string.isRequired,
    csrfToken: PropTypes.string.isRequired,
  };

  state = {
    username: '',
    email: '',
    password1: '',
    password2: '',
    first_name: '',
    last_name: '',
    localError: '',
    success: '',
    loading: false,
  };

  handleSubmit = async (e) => {
    e.preventDefault();
    e.stopPropagation();

    const { csrfToken } = this.props;
    const { username, email, password1, password2, first_name, last_name } = this.state;

    // Basic validation
    if (password1 !== password2) {
      this.setState({ localError: 'Passwords do not match' });
      return;
    }

    if (password1.length < 8) {
      this.setState({ localError: 'Password must be at least 8 characters long' });
      return;
    }

    console.log('🔍 Register attempt');
    console.log('🔑 CSRF token from prop:', csrfToken ? 'Present' : 'Missing');

    this.setState({ localError: '', success: '', loading: true });

    try {
      const response = await fetch(`${API_BASE_URL}/wt/api/auth/register/`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-CSRFToken': csrfToken,
        },
        credentials: 'include',
        body: JSON.stringify({ 
          username, 
          email, 
          password1, 
          password2,
          first_name,
          last_name 
        }),
      });

      if (response.ok) {
        const data = await response.json();
        console.log('✅ Registration successful:', data);
        this.setState({ 
          success: 'Registration successful! Please check your email for verification.' 
        });
        
        // Redirect to login after success
        setTimeout(() => {
          window.location.href = '/auth/login';
        }, 2000);
      } else {
        const errorData = await response.json();
        
        // Handle field-specific errors
        if (errorData.username) {
          this.setState({ localError: `Username: ${errorData.username[0]}` });
        } else if (errorData.email) {
          this.setState({ localError: `Email: ${errorData.email[0]}` });
        } else if (errorData.password1) {
          this.setState({ localError: `Password: ${errorData.password1[0]}` });
        } else {
          this.setState({
            localError: errorData.detail || 'Registration failed. Please try again.',
          });
        }
      }
    } catch (err) {
      console.error('❌ Network error:', err);
      this.setState({ localError: 'Network error occurred. Please try again.' });
    } finally {
      this.setState({ loading: false });
    }
  };

  handleInputChange = (field) => (e) => {
    this.setState({ [field]: e.target.value });
  };

  render() {
    const { title, csrfToken } = this.props;
    const { 
      username, 
      email, 
      password1, 
      password2, 
      first_name, 
      last_name, 
      localError, 
      success, 
      loading 
    } = this.state;

    if (!csrfToken) {
      return (
        <div className={styles.container}>
          <div className={styles.error}>
            Registration system not properly configured. Missing CSRF token from props.
          </div>
        </div>
      );
    }

    return (
      <div className={styles.container}>
        <h1 className={styles.title}>{title}</h1>

        {localError && (
          <div className={styles.error} role="alert">
            <span>{localError}</span>
          </div>
        )}

        {success && (
          <div className={styles.success} role="alert">
            <span>{success}</span>
          </div>
        )}

        <form onSubmit={this.handleSubmit} className={styles.form}>
          <div className={styles.formRow}>
            <div className={styles.formGroup}>
              <label htmlFor="first_name" className={styles.label}>First Name</label>
              <input
                type="text"
                id="first_name"
                value={first_name}
                onChange={this.handleInputChange('first_name')}
                className={styles.input}
              />
            </div>

            <div className={styles.formGroup}>
              <label htmlFor="last_name" className={styles.label}>Last Name</label>
              <input
                type="text"
                id="last_name"
                value={last_name}
                onChange={this.handleInputChange('last_name')}
                className={styles.input}
              />
            </div>
          </div>

          <div className={styles.formGroup}>
            <label htmlFor="username" className={styles.label}>Username *</label>
            <input
              type="text"
              id="username"
              value={username}
              onChange={this.handleInputChange('username')}
              className={styles.input}
              required
            />
          </div>

          <div className={styles.formGroup}>
            <label htmlFor="email" className={styles.label}>Email *</label>
            <input
              type="email"
              id="email"
              value={email}
              onChange={this.handleInputChange('email')}
              className={styles.input}
              required
            />
          </div>

          <div className={styles.formGroup}>
            <label htmlFor="password1" className={styles.label}>Password *</label>
            <input
              type="password"
              id="password1"
              value={password1}
              onChange={this.handleInputChange('password1')}
              className={styles.input}
              required
              minLength={8}
            />
            <p className={styles.helpText}>Password must be at least 8 characters long</p>
          </div>

          <div className={styles.formGroup}>
            <label htmlFor="password2" className={styles.label}>Confirm Password *</label>
            <input
              type="password"
              id="password2"
              value={password2}
              onChange={this.handleInputChange('password2')}
              className={styles.input}
              required
              minLength={8}
            />
          </div>

          <div className={styles.actions}>
            <button type="submit" disabled={loading} className={styles.button}>
              {loading ? 'Creating Account...' : 'Create Account'}
            </button>
          </div>
        </form>

        <div className={styles.footer}>
          <p>
            Already have an account? <Link href="/auth/login" className={styles.link}>Sign In</Link>
          </p>
        </div>
      </div>
    );
  }
}

export default basePageWrap(RegisterPage);