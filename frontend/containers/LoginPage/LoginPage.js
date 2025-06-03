// ./containers/LoginPage/LoginPage.js
import React, { PureComponent } from 'react';
import PropTypes from 'prop-types';
import { basePageWrap } from '../BasePage';
import Link from 'next/link';
import styles from './LoginPage.module.css';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8081';

class LoginPage extends PureComponent {
  static defaultProps = {
    title: 'Login',
    csrfToken: '',
  };

  static propTypes = {
    title: PropTypes.string.isRequired,
    csrfToken: PropTypes.string.isRequired,
  };

  state = {
    username: '',
    password: '',
    localError: '',
    loading: false,
  };

  handleSubmit = async (e) => {
    e.preventDefault();
    e.stopPropagation();

    const { csrfToken } = this.props;
    const { username, password } = this.state;

    console.log('🔍 Direct login attempt');
    console.log('🔑 CSRF token from prop:', csrfToken ? 'Present' : 'Missing');

    this.setState({ localError: '', loading: true });

    try {
      const response = await fetch(`${API_BASE_URL}/wt/api/auth/login/`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-CSRFToken': csrfToken,
        },
        credentials: 'include',
        body: JSON.stringify({ username, password }),
      });

      if (response.ok) {
        const responseText = await response.text();
        try {
          const data = JSON.parse(responseText);
          console.log('✅ Login successful:', data);
          
          // Redirect to home or intended page
          window.location.href = '/';
        } catch (parseError) {
          console.error('❌ JSON Parse failed. Response was:', responseText);
          // Still redirect on successful response even if JSON parsing fails
          window.location.href = '/';
        }
      } else {
        const errorData = await response.json();
        this.setState({
          localError: errorData.detail || 'Login failed. Please check your credentials.',
        });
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
    const { username, password, localError, loading } = this.state;

    if (!csrfToken) {
      return (
        <div className={styles.container}>
          <div className={styles.error}>
            Login system not properly configured. Missing CSRF token from props.
            <br />
            DEBUG: csrfToken = {JSON.stringify(csrfToken)}
          </div>
        </div>
      );
    }

    return (
      <div className={styles.container}>
        <h1 className={styles.title}>{title}</h1>

        <div style={{ background: '#f0f0f0', padding: '10px', marginBottom: '20px', fontSize: '12px' }}>
          <strong>Debug Info:</strong><br />
          CSRF Token: {csrfToken ? '✅ Present' : '❌ Missing'}<br />
          Token Preview: {csrfToken ? csrfToken.substring(0, 10) + '...' : 'None'}
        </div>

        {localError && (
          <div className={styles.error} role="alert">
            <span>{typeof localError === 'object' ? JSON.stringify(localError) : localError}</span>
          </div>
        )}

        <form onSubmit={this.handleSubmit} className={styles.form}>
          <div className={styles.formGroup}>
            <label htmlFor="username" className={styles.label}>Username</label>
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
            <label htmlFor="password" className={styles.label}>Password</label>
            <input
              type="password"
              id="password"
              value={password}
              onChange={this.handleInputChange('password')}
              className={styles.input}
              required
            />
          </div>

          <div className={styles.actions}>
            <button type="submit" disabled={loading} className={styles.button}>
              {loading ? 'Logging in...' : 'Sign In'}
            </button>
          </div>
        </form>

        <div className={styles.footer}>
          <p>
            Don't have an account? <Link href="auth/register" className={styles.link}>Register</Link>
          </p>
        </div>

        <div className={styles.links}>
          <Link href="auth/password-reset" className={styles.link}>Forgot Password?</Link>
        </div>
      </div>
    );
  }
}

export default basePageWrap(LoginPage);