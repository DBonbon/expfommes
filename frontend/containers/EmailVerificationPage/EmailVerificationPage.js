// ./containers/EmailVerificationPage/EmailVerificationPage.js
import React, { PureComponent } from 'react';
import PropTypes from 'prop-types';
import { basePageWrap } from '../BasePage';
import Link from 'next/link';
import { withRouter } from 'next/router';
import styles from './EmailVerificationPage.module.css';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8081';

class EmailVerificationPage extends PureComponent {
  static defaultProps = {
    title: 'Email Verification',
    csrfToken: '',
  };

  static propTypes = {
    title: PropTypes.string.isRequired,
    csrfToken: PropTypes.string.isRequired,
    router: PropTypes.object.isRequired,
  };

  state = {
    localError: '',
    success: '',
    loading: true,
    verificationComplete: false,
  };

  componentDidMount() {
    this.verifyEmail();
  }

  verifyEmail = async () => {
    const { csrfToken, router } = this.props;
    const { key } = router.query;

    if (!key) {
      this.setState({ 
        loading: false,
        localError: 'Invalid verification link. No verification key found.' 
      });
      return;
    }

    console.log('🔍 Email verification attempt');
    console.log('🔑 CSRF token from prop:', csrfToken ? 'Present' : 'Missing');

    try {
      const response = await fetch(`${API_BASE_URL}/wt/api/auth/email/verify/`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-CSRFToken': csrfToken,
        },
        credentials: 'include',
        body: JSON.stringify({ key }),
      });

      if (response.ok) {
        const data = await response.json();
        console.log('✅ Email verification successful:', data);
        this.setState({ 
          success: 'Email successfully verified! You can now sign in.',
          verificationComplete: true 
        });
      } else {
        const errorData = await response.json();
        this.setState({
          localError: errorData.detail || 'Email verification failed. The link may be invalid or expired.',
        });
      }
    } catch (err) {
      console.error('❌ Network error:', err);
      this.setState({ localError: 'Network error occurred. Please try again.' });
    } finally {
      this.setState({ loading: false });
    }
  };

  handleRetryVerification = () => {
    this.setState({ 
      loading: true, 
      localError: '', 
      success: '' 
    });
    this.verifyEmail();
  };

  render() {
    const { title, csrfToken } = this.props;
    const { localError, success, loading, verificationComplete } = this.state;

    if (!csrfToken) {
      return (
        <div className={styles.container}>
          <div className={styles.error}>
            Email verification system not properly configured. Missing CSRF token from props.
          </div>
        </div>
      );
    }

    return (
      <div className={styles.container}>
        <h1 className={styles.title}>{title}</h1>

        {loading && (
          <div className={styles.loading}>
            <div className={styles.spinner}></div>
            <p>Verifying your email address...</p>
          </div>
        )}

        {!loading && success && (
          <div className={styles.successContainer}>
            <div className={styles.success} role="alert">
              <span>{success}</span>
            </div>
            
            <div className={styles.verificationSuccess}>
              <div className={styles.checkmark}>✓</div>
              <h2>Email Verified Successfully!</h2>
              <p>Your email address has been confirmed. You can now access all features of your account.</p>
              
              <div className={styles.actions}>
                <Link href="/auth/login" className={styles.button}>
                  Continue to Sign In
                </Link>
              </div>
            </div>
          </div>
        )}

        {!loading && localError && (
          <div className={styles.errorContainer}>
            <div className={styles.error} role="alert">
              <span>{localError}</span>
            </div>
            
            <div className={styles.verificationError}>
              <div className={styles.errorIcon}>✗</div>
              <h2>Verification Failed</h2>
              <p>
                The verification link may be invalid, expired, or already used. 
                Please try requesting a new verification email.
              </p>
              
              <div className={styles.actions}>
                <button 
                  onClick={this.handleRetryVerification}
                  className={styles.linkButton}
                >
                  Try Again
                </button>
                <Link href="/register" className={styles.button}>
                  Back to Registration
                </Link>
              </div>
            </div>
          </div>
        )}

        <div className={styles.footer}>
          <p>
            Need help? <Link href="/contact" className={styles.link}>Contact Support</Link>
          </p>
          <p>
            Back to <Link href="/auth/login" className={styles.link}>Sign In</Link>
          </p>
        </div>
      </div>
    );
  }
}

export default withRouter(basePageWrap(EmailVerificationPage));