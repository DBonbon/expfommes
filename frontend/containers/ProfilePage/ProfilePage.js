// ./containers/ProfilePage/ProfilePage.js
import React, { PureComponent } from 'react';
import PropTypes from 'prop-types';
import { basePageWrap } from '../BasePage';
import { Router } from 'next/router';
import styles from './ProfilePage.module.css';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8081';

// CountrySelector Component
const CountrySelector = ({ value, onChange }) => {
  const countries = [
    { code: '', name: 'Select a country' },
    { code: 'IL', name: 'Israel' },
    { code: 'CH', name: 'Switzerland' },
    { code: 'ES', name: 'Spain' },
    { code: 'US', name: 'United States' },
    { code: 'GB', name: 'United Kingdom' },
    { code: 'CA', name: 'Canada' },
    { code: 'AU', name: 'Australia' },
  ];

  return (
    <select
      value={value}
      onChange={(e) => onChange(e.target.value)}
      className={styles.select}
    >
      {countries.map((country) => (
        <option key={country.code} value={country.code}>
          {country.name}
        </option>
      ))}
    </select>
  );
};

class ProfilePage extends PureComponent {
  static defaultProps = {
    title: 'Profile',
    csrfToken: '',
  };

  static propTypes = {
    title: PropTypes.string.isRequired,
    csrfToken: PropTypes.string.isRequired,
    router: PropTypes.object.isRequired,
  };

  state = {
    loading: false,
    localError: '',
    success: '',
    showDeleteConfirm: false,
    user: null,
    formData: {
      first_name: '',
      last_name: '',
      display_name: '',
      date_of_birth: '',
      address1: '',
      address2: '',
      zip_code: '',
      city: '',
      country: '',
      mobile_phone: '',
      additional_information: '',
    },
  };

  componentDidMount() {
    this.fetchUserProfile();
  }

  fetchUserProfile = async () => {
    const { csrfToken } = this.props;
    this.setState({ loading: true, localError: '' });

    try {
      const response = await fetch(`${API_BASE_URL}/wt/api/auth/user/`, {
        method: 'GET',
        headers: {
          'Content-Type': 'application/json',
          'X-CSRFToken': csrfToken,
        },
        credentials: 'include',
      });

      if (response.ok) {
        const user = await response.json();
        this.setState({
          user,
          formData: {
            first_name: user.first_name || '',
            last_name: user.last_name || '',
            display_name: user.display_name || '',
            date_of_birth: user.date_of_birth || '',
            address1: user.address1 || '',
            address2: user.address2 || '',
            zip_code: user.zip_code || '',
            city: user.city || '',
            country: user.country || '',
            mobile_phone: user.mobile_phone || '',
            additional_information: user.additional_information || '',
          },
        });
      } else if (response.status === 401) {
        // User not authenticated, redirect to login
        this.props.router.push('/login');
      } else {
        const errorData = await response.json();
        this.setState({ localError: errorData.detail || 'Failed to load profile' });
      }
    } catch (err) {
      console.error('❌ Profile fetch error:', err);
      this.setState({ localError: 'Network error occurred. Please try again.' });
    } finally {
      this.setState({ loading: false });
    }
  };

  handleChange = (e) => {
    const { name, value } = e.target;
    this.setState(prevState => ({
      formData: {
        ...prevState.formData,
        [name]: value,
      },
    }));
  };

  handleCountryChange = (value) => {
    this.setState(prevState => ({
      formData: {
        ...prevState.formData,
        country: value,
      },
    }));
  };

  handleSubmit = async (e) => {
    e.preventDefault();
    e.stopPropagation();

    const { csrfToken } = this.props;
    const { formData } = this.state;

    this.setState({ localError: '', success: '', loading: true });

    try {
      // Filter out empty fields for partial updates
      const updatedFormData = Object.fromEntries(
        Object.entries(formData).filter(([_, value]) => 
          value !== undefined && value !== null && value !== ''
        )
      );

      const response = await fetch(`${API_BASE_URL}/wt/api/auth/user/update/`, {
        method: 'PATCH',
        headers: {
          'Content-Type': 'application/json',
          'X-CSRFToken': csrfToken,
        },
        credentials: 'include',
        body: JSON.stringify(updatedFormData),
      });

      if (response.ok) {
        const updatedUser = await response.json();
        this.setState({ 
          success: 'Profile updated successfully!',
          user: updatedUser 
        });
        
        // Redirect after success
        setTimeout(() => {
          this.props.router.push('/');
        }, 1500);
      } else {
        const errorData = await response.json();
        this.setState({
          localError: errorData.detail || 'Failed to update profile',
        });
      }
    } catch (err) {
      console.error('❌ Profile update error:', err);
      this.setState({ localError: 'Network error occurred. Please try again.' });
    } finally {
      this.setState({ loading: false });
    }
  };

  handleLogout = async () => {
    const { csrfToken } = this.props;

    try {
      await fetch(`${API_BASE_URL}/wt/api/auth/logout/`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-CSRFToken': csrfToken,
        },
        credentials: 'include',
      });
    } catch (err) {
      console.error('❌ Logout error:', err);
    } finally {
      this.props.router.push('/login');
    }
  };

  handleBackToApp = () => {
    window.location.href = '/';
  };

  handleDeleteAccount = async () => {
    const { csrfToken } = this.props;

    this.setState({ loading: true, localError: '' });

    try {
      const response = await fetch(`${API_BASE_URL}/wt/api/auth/user/delete/`, {
        method: 'DELETE',
        headers: {
          'Content-Type': 'application/json',
          'X-CSRFToken': csrfToken,
        },
        credentials: 'include',
      });

      if (response.ok) {
        this.setState({ success: 'Account deleted successfully' });
        setTimeout(() => {
          this.props.router.push('/login');
        }, 1000);
      } else {
        const errorData = await response.json();
        this.setState({ localError: errorData.detail || 'Failed to delete account' });
      }
    } catch (err) {
      console.error('❌ Delete account error:', err);
      this.setState({ localError: 'Network error occurred. Please try again.' });
    } finally {
      this.setState({ loading: false });
    }
  };

  render() {
    const { title, csrfToken } = this.props;
    const { 
      loading, 
      localError, 
      success, 
      showDeleteConfirm, 
      user, 
      formData 
    } = this.state;

    if (!csrfToken) {
      return (
        <div className={styles.container}>
          <div className={styles.error}>
            Profile system not properly configured. Missing CSRF token from props.
          </div>
        </div>
      );
    }

    if (loading && !user) {
      return <div className={styles.loading}>Loading profile...</div>;
    }

    return (
      <div className={styles.container}>
        <div className={styles.header}>
          <div className={styles.headerLeft}>
            <button
              onClick={this.handleBackToApp}
              className={styles.backButton}
            >
              Back to App
            </button>
          </div>
          <h1 className={styles.title}>{title}</h1>
          <div className={styles.headerRight}>
            <button
              onClick={this.handleLogout}
              className={styles.logoutButton}
            >
              Logout
            </button>
          </div>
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
        
        <form onSubmit={this.handleSubmit} className={styles.form}>
          <div className={styles.formRow}>
            <div className={styles.formGroup}>
              <label htmlFor="first_name" className={styles.label}>
                First Name
              </label>
              <input
                type="text"
                id="first_name"
                name="first_name"
                value={formData.first_name}
                onChange={this.handleChange}
                className={styles.input}
              />
            </div>
            
            <div className={styles.formGroup}>
              <label htmlFor="last_name" className={styles.label}>
                Last Name
              </label>
              <input
                type="text"
                id="last_name"
                name="last_name"
                value={formData.last_name}
                onChange={this.handleChange}
                className={styles.input}
              />
            </div>
          </div>
          
          <div className={styles.formGroup}>
            <label htmlFor="display_name" className={styles.label}>
              Display Name
            </label>
            <input
              type="text"
              id="display_name"
              name="display_name"
              value={formData.display_name}
              onChange={this.handleChange}
              className={styles.input}
            />
            <p className={styles.helpText}>This will be shown when commenting.</p>
          </div>
          
          <div className={styles.formGroup}>
            <label htmlFor="date_of_birth" className={styles.label}>
              Date of Birth
            </label>
            <input
              type="date"
              id="date_of_birth"
              name="date_of_birth"
              value={formData.date_of_birth}
              onChange={this.handleChange}
              className={styles.input}
            />
          </div>
          
          <div className={styles.formGroup}>
            <label htmlFor="address1" className={styles.label}>
              Address Line 1
            </label>
            <input
              type="text"
              id="address1"
              name="address1"
              value={formData.address1}
              onChange={this.handleChange}
              className={styles.input}
            />
          </div>
          
          <div className={styles.formGroup}>
            <label htmlFor="address2" className={styles.label}>
              Address Line 2
            </label>
            <input
              type="text"
              id="address2"
              name="address2"
              value={formData.address2}
              onChange={this.handleChange}
              className={styles.input}
            />
          </div>
          
          <div className={styles.formRow}>
            <div className={styles.formGroup}>
              <label htmlFor="city" className={styles.label}>
                City
              </label>
              <input
                type="text"
                id="city"
                name="city"
                value={formData.city}
                onChange={this.handleChange}
                className={styles.input}
              />
            </div>
            
            <div className={styles.formGroup}>
              <label htmlFor="zip_code" className={styles.label}>
                Zip Code
              </label>
              <input
                type="text"
                id="zip_code"
                name="zip_code"
                value={formData.zip_code}
                onChange={this.handleChange}
                className={styles.input}
              />
            </div>
            
            <div className={styles.formGroup}>
              <label htmlFor="country" className={styles.label}>
                Country
              </label>
              <CountrySelector 
                value={formData.country} 
                onChange={this.handleCountryChange} 
              />
            </div>
          </div>
          
          <div className={styles.formGroup}>
            <label htmlFor="mobile_phone" className={styles.label}>
              Mobile Phone
            </label>
            <input
              type="tel"
              id="mobile_phone"
              name="mobile_phone"
              placeholder="+1234567890"
              value={formData.mobile_phone}
              onChange={this.handleChange}
              className={styles.input}
            />
            <p className={styles.helpText}>Format: +[country code][number]</p>
          </div>
          
          <div className={styles.formGroup}>
            <label htmlFor="additional_information" className={styles.label}>
              Additional Information
            </label>
            <textarea
              id="additional_information"
              name="additional_information"
              rows={4}
              value={formData.additional_information}
              onChange={this.handleChange}
              className={styles.textarea}
            />
          </div>
          
          <div className={styles.actions}>
            <button
              type="submit"
              disabled={loading}
              className={styles.button}
            >
              {loading ? 'Updating...' : 'Update Profile'}
            </button>
          </div>
        </form>
        
        <div className={styles.dangerZone}>
          <h2 className={styles.dangerTitle}>Danger Zone</h2>
          
          {!showDeleteConfirm ? (
            <button 
              onClick={() => this.setState({ showDeleteConfirm: true })} 
              className={styles.deleteButton}
            >
              Delete Account
            </button>
          ) : (
            <div className={styles.deleteConfirm}>
              <p>Are you sure you want to delete your account? This action cannot be undone.</p>
              <div className={styles.deleteActions}>
                <button 
                  onClick={() => this.setState({ showDeleteConfirm: false })} 
                  className={styles.cancelButton}
                >
                  Cancel
                </button>
                <button 
                  onClick={this.handleDeleteAccount} 
                  className={styles.confirmDeleteButton}
                >
                  Yes, Delete My Account
                </button>
              </div>
            </div>
          )}
        </div>
      </div>
    );
  }
}

export default basePageWrap(ProfilePage);