// ./containers/PasswordResetPage/PasswordResetPage.js
import React, { PureComponent } from 'react';
import PropTypes from 'prop-types';
import { basePageWrap } from '../BasePage';
import Link from 'next/link';
import styles from './PasswordResetPage.module.css';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8081';

class PasswordResetPage extends PureComponent {
  static defaultProps = {
    title: 'Reset Password',
    csrfToken: '',
  };

  static propTypes = {
    title: PropTypes.string.isRequired,
    csrfToken: PropTypes.string.isRequired,
  };

  state = {
    email: '',
    localError: '',
    success: '',
    loading: false,
    emailSent: false,
  };

  handleSubmit = async (e) => {
    e.preventDefault();
    e.stopPropagation();

    const { csrfToken } = this.props;
    const { email } = this.state;

    if (!email) {
      this.setState({ localError: 'Please enter your email address' });
      return;
    }

    console.log('🔍 Password reset request');
    console.log('🔑 CSRF token from prop:', csrfToken ? 'Present' : 'Missing');

    this.setState({ localError: '', success: '', loading: true });

    try {
      const response = await fetch(`${API_BASE_URL}/wt/api/auth/password/reset/`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-CSRFToken': csrfToken,
        },
        credentials: 'include',
        body: JSON.stringify({ email }),
      });

      if (response.ok) {
        const data = await response.json();
        console.log('✅ Password reset email sent:', data);
        this.setState({ 
          success: 'Password reset email has been sent! Please check your inbox.',
          emailSent: true 
        });
      } else {
        const errorData = await response.json();
        
        if (errorData.email) {
          this.setState({ localError: `Email: ${errorData.email[0]}` });
        } else {
          this.setState({
            localError: errorData.detail || 'Failed to send password reset email.',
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

  handleResendEmail = () => {
    this.setState({ emailSent: false, success: '', localError: '' });
  };

  render() {
    const { title, csrfToken } = this.props;
    const { email, localError, success, loading, emailSent } = this.state;

    if (!csrfToken) {
      return (
        <div className={styles.container}>
          <div className={styles.error}>
            Password reset system not properly configured. Missing CSRF token from props.
          </div>
        </div>
      );
    }

    return (
      <div className={styles.container}>
        <h1 className={styles.title}>{title}</h1>

        {!emailSent ? (
          <>
            <p className={styles.description}>
              Enter your email address and we'll send you a link to reset your password.
            </p>

            {localError && (
              <div className={styles.error} role="alert">
                <span>{localError}</span>
              </div>
            )}

            <form onSubmit={this.handleSubmit} className={styles.form}>
              <div className={styles.formGroup}>
                <label htmlFor="email" className={styles.label}>Email Address</label>
                <input
                  type="email"
                  id="email"
                  value={email}
                  onChange={this.handleInputChange('email')}
                  className={styles.input}
                  placeholder="Enter your email address"
                  required
                />
              </div>

              <div className={styles.actions}>
                <button type="submit" disabled={loading} className={styles.button}>
                  {loading ? 'Sending...' : 'Send Reset Link'}
                </button>
              </div>
            </form>
          </>
        ) : (
          <div className={styles.successContainer}>
            {success && (
              <div className={styles.success} role="alert">
                <span>{success}</span>
              </div>
            )}
            
            <div className={styles.instructions}>
              <h2>Check Your Email</h2>
              <p>
                We've sent a password reset link to <strong>{email}</strong>
              </p>
              <p>
                Please check your email and click the link to reset your password. 
                The link will expire in 24 hours.
              </p>
              
              <div className={styles.emailActions}>
                <button 
                  onClick={this.handleResendEmail}
                  className={styles.linkButton}
                >
                  Didn't receive the email? Try again
                </button>
              </div>
            </div>
          </div>
        )}

        <div className={styles.footer}>
          <p>
            Remember your password? <Link href="/auth/login" className={styles.link}>Sign In</Link>
          </p>
          <p>
            Don't have an account? <Link href="/register" className={styles.link}>Register</Link>
          </p>
        </div>
      </div>
    );
  }
}

export default basePageWrap(PasswordResetPage);