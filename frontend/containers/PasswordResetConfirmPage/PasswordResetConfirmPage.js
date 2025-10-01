// ./containers/PasswordResetConfirmPage/PasswordResetConfirmPage.js
import React, { PureComponent } from 'react';
import PropTypes from 'prop-types';
import { basePageWrap } from '../BasePage';
import Link from 'next/link';
import { withRouter } from 'next/router';
import styles from './PasswordResetConfirmPage.module.css';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8081';

class PasswordResetConfirmPage extends PureComponent {
  static defaultProps = {
    title: 'Reset Password',
    csrfToken: '',
  };

  static propTypes = {
    title: PropTypes.string.isRequired,
    csrfToken: PropTypes.string.isRequired,
    router: PropTypes.object.isRequired,
  };

  state = {
    new_password1: '',
    new_password2: '',
    localError: '',
    success: '',
    loading: false,
    tokenValid: null,
  };

  componentDidMount() {
    this.validateToken();
  }

  validateToken = () => {
    const { router } = this.props;
    const { uid, token } = router.query;
    
    if (!uid || !token) {
      this.setState({ 
        tokenValid: false, 
        localError: 'Invalid password reset link. Please request a new one.' 
      });
    } else {
      this.setState({ tokenValid: true });
    }
  };

  handleSubmit = async (e) => {
    e.preventDefault();
    e.stopPropagation();

    const { csrfToken, router } = this.props;
    const { new_password1, new_password2 } = this.state;
    const { uid, token } = router.query;

    // Basic validation
    if (new_password1 !== new_password2) {
      this.setState({ localError: 'Passwords do not match' });
      return;
    }

    if (new_password1.length < 8) {
      this.setState({ localError: 'Password must be at least 8 characters long' });
      return;
    }

    console.log('🔍 Password reset confirm attempt');
    console.log('🔑 CSRF token from prop:', csrfToken ? 'Present' : 'Missing');

    this.setState({ localError: '', success: '', loading: true });

    try {
      const response = await fetch(`${API_BASE_URL}/wt/api/auth/password/reset/confirm/`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-CSRFToken': csrfToken,
        },
        credentials: 'include',
        body: JSON.stringify({ 
          uid,
          token,
          new_password1, 
          new_password2 
        }),
      });

      if (response.ok) {
        const data = await response.json();
        console.log('✅ Password reset successful:', data);
        this.setState({ 
          success: 'Password has been reset successfully! Redirecting to login...' 
        });
        
        // Redirect to login after success
        setTimeout(() => {
          router.push('/login');
        }, 2000);
      } else {
        const errorData = await response.json();
        
        if (errorData.new_password1) {
          this.setState({ localError: `Password: ${errorData.new_password1[0]}` });
        } else if (errorData.token) {
          this.setState({ localError: 'Invalid or expired reset link. Please request a new one.' });
        } else {
          this.setState({
            localError: errorData.detail || 'Failed to reset password. Please try again.',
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
      new_password1, 
      new_password2, 
      localError, 
      success, 
      loading, 
      tokenValid 
    } = this.state;

    if (!csrfToken) {
      return (
        <div className={styles.container}>
          <div className={styles.error}>
            Password reset system not properly configured. Missing CSRF token from props.
          </div>
        </div>
      );
    }

    if (tokenValid === false) {
      return (
        <div className={styles.container}>
          <h1 className={styles.title}>Invalid Reset Link</h1>
          <div className={styles.error}>
            This password reset link is invalid or has expired.
          </div>
          <div className={styles.actions}>
            <Link href="/password-reset" className={styles.button}>
              Request New Reset Link
            </Link>
          </div>
        </div>
      );
    }

    if (tokenValid === null) {
      return (
        <div className={styles.container}>
          <div className={styles.loading}>Validating reset link...</div>
        </div>
      );
    }

    return (
      <div className={styles.container}>
        <h1 className={styles.title}>{title}</h1>

        <p className={styles.description}>
          Enter your new password below.
        </p>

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
          <div className={styles.formGroup}>
            <label htmlFor="new_password1" className={styles.label}>New Password</label>
            <input
              type="password"
              id="new_password1"
              value={new_password1}
              onChange={this.handleInputChange('new_password1')}
              className={styles.input}
              required
              minLength={8}
            />
            <p className={styles.helpText}>Password must be at least 8 characters long</p>
          </div>

          <div className={styles.formGroup}>
            <label htmlFor="new_password2" className={styles.label}>Confirm New Password</label>
            <input
              type="password"
              id="new_password2"
              value={new_password2}
              onChange={this.handleInputChange('new_password2')}
              className={styles.input}
              required
              minLength={8}
            />
          </div>

          <div className={styles.actions}>
            <button type="submit" disabled={loading} className={styles.button}>
              {loading ? 'Resetting Password...' : 'Reset Password'}
            </button>
          </div>
        </form>

        <div className={styles.footer}>
          <p>
            Remember your password? <Link href="/auth/login" className={styles.link}>Sign In</Link>
          </p>
        </div>
      </div>
    );
  }
}

export default withRouter(basePageWrap(PasswordResetConfirmPage));