// ./containers/VerificationSentPage/VerificationSentPage.js
import React, { PureComponent } from 'react';
import PropTypes from 'prop-types';
import { basePageWrap } from '../BasePage';
import Link from 'next/link';
import { withRouter } from 'next/router';
import styles from './VerificationSentPage.module.css';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8081';

class VerificationSentPage extends PureComponent {
  static defaultProps = {
    title: 'Verification Email Sent',
    csrfToken: '',
  };

  static propTypes = {
    title: PropTypes.string.isRequired,
    csrfToken: PropTypes.string.isRequired,
    router: PropTypes.object.isRequired,
  };

  state = {
    email: '',
    localError: '',
    success: '',
    loading: false,
    resendCooldown: 0,
  };

  componentDidMount() {
    // Get email from query params or local storage
    const { router } = this.props;
    const email = router.query.email || localStorage.getItem('registration_email') || '';
    this.setState({ email });

    // Start cooldown timer if resend was recently used
    const lastResend = localStorage.getItem('last_verification_resend');
    if (lastResend) {
      const timeSinceResend = Date.now() - parseInt(lastResend);
      const remainingCooldown = Math.max(0, 60000 - timeSinceResend); // 60 second cooldown
      
      if (remainingCooldown > 0) {
        this.setState({ resendCooldown: Math.ceil(remainingCooldown / 1000) });
        this.startCooldownTimer();
      }
    }
  }

  startCooldownTimer = () => {
    const timer = setInterval(() => {
      this.setState(prevState => {
        if (prevState.resendCooldown <= 1) {
          clearInterval(timer);
          return { resendCooldown: 0 };
        }
        return { resendCooldown: prevState.resendCooldown - 1 };
      });
    }, 1000);
  };

  handleResendVerification = async () => {
    const { csrfToken } = this.props;
    const { email } = this.state;

    if (!email) {
      this.setState({ localError: 'Email address not found. Please register again.' });
      return;
    }

    console.log('🔍 Resend verification email attempt');
    console.log('🔑 CSRF token from prop:', csrfToken ? 'Present' : 'Missing');

    this.setState({ localError: '', success: '', loading: true });

    try {
      // Note: You might need to create a specific resend endpoint or 
      // use the register endpoint again to trigger email resend
      const response = await fetch(`${API_BASE_URL}/wt/api/auth/email/resend/`, {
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
        console.log('✅ Verification email resent:', data);
        this.setState({ 
          success: 'Verification email has been resent! Please check your inbox.',
          resendCooldown: 60 
        });
        
        // Set cooldown timestamp
        localStorage.setItem('last_verification_resend', Date.now().toString());
        this.startCooldownTimer();
      } else {
        const errorData = await response.json();
        this.setState({
          localError: errorData.detail || 'Failed to resend verification email.',
        });
      }
    } catch (err) {
      console.error('❌ Network error:', err);
      this.setState({ localError: 'Network error occurred. Please try again.' });
    } finally {
      this.setState({ loading: false });
    }
  };

  handleChangeEmail = () => {
    // Clear stored email and redirect to register
    localStorage.removeItem('registration_email');
    this.props.router.push('/register');
  };

  render() {
    const { title, csrfToken } = this.props;
    const { email, localError, success, loading, resendCooldown } = this.state;

    if (!csrfToken) {
      return (
        <div className={styles.container}>
          <div className={styles.error}>
            Verification system not properly configured. Missing CSRF token from props.
          </div>
        </div>
      );
    }

    return (
      <div className={styles.container}>
        <h1 className={styles.title}>{title}</h1>

        <div className={styles.emailSentIcon}>
          <div className={styles.mailIcon}>📧</div>
        </div>

        <div className={styles.content}>
          <h2>Check Your Email</h2>
          
          {email && (
            <p className={styles.emailAddress}>
              We've sent a verification email to:
              <br />
              <strong>{email}</strong>
            </p>
          )}
          
          <div className={styles.instructions}>
            <h3>Next Steps:</h3>
            <ol>
              <li>Check your email inbox (and spam folder)</li>
              <li>Click the verification link in the email</li>
              <li>Complete your account setup</li>
            </ol>
          </div>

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

          <div className={styles.actions}>
            {resendCooldown > 0 ? (
              <button disabled className={styles.buttonDisabled}>
                Resend in {resendCooldown}s
              </button>
            ) : (
              <button 
                onClick={this.handleResendVerification}
                disabled={loading}
                className={styles.button}
              >
                {loading ? 'Sending...' : 'Resend Verification Email'}
              </button>
            )}
          </div>

          <div className={styles.troubleshooting}>
            <h3>Didn't receive the email?</h3>
            <ul>
              <li>Check your spam or junk folder</li>
              <li>Make sure {email} is correct</li>
              <li>Add our domain to your email whitelist</li>
              <li>Wait a few minutes - emails can be delayed</li>
            </ul>
            
            <div className={styles.helpActions}>
              <button 
                onClick={this.handleChangeEmail}
                className={styles.linkButton}
              >
                Use Different Email Address
              </button>
            </div>
          </div>
        </div>

        <div className={styles.footer}>
          <p>
            Already verified? <Link href="/auth/login" className={styles.link}>Sign In</Link>
          </p>
          <p>
            Need help? <Link href="/contact" className={styles.link}>Contact Support</Link>
          </p>
        </div>
      </div>
    );
  }
}

export default withRouter(basePageWrap(VerificationSentPage));