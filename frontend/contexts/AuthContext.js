// contexts/AuthContext.js
import React, { createContext, useState, useEffect } from 'react';
import { useRouter } from 'next/router';
import axios from 'axios';
import { ensureCsrfToken } from '../utils/getCsrfToken';

export const AuthContext = createContext({
  user: null,
  token: null,
  isAuthenticated: false,
  loading: false,
  login: async () => {},
  register: async () => {},
  logout: () => {},
  updateProfile: async () => {},
  resetPassword: async () => {},
  confirmPasswordReset: async () => {},
  verifyEmail: async () => {},
  checkEmailVerificationStatus: async () => {},
  deleteAccount: async () => {},
});

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8081';

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [token, setToken] = useState(null);
  const [loading, setLoading] = useState(true);
  const router = useRouter();

  // The real login/register/profile pages use Django session cookies, not
  // a stored token - so authentication state is determined by asking the
  // backend whether a valid session cookie is present, not by reading
  // localStorage (which the real pages never write to).
  useEffect(() => {
    let cancelled = false;

    const checkSession = async () => {
      try {
        const response = await fetch(`${API_URL}/wt/api/auth/user/`, {
          method: 'GET',
          credentials: 'include',
        });
        if (!cancelled) {
          if (response.ok) {
            const data = await response.json();
            setUser(data);
          } else {
            setUser(null);
          }
        }
      } catch {
        if (!cancelled) setUser(null);
      } finally {
        if (!cancelled) setLoading(false);
      }
    };

    checkSession();
    return () => { cancelled = true; };
  }, []);

  axios.defaults.withCredentials = true;

  const login = async (username, password) => {
    try {
      setLoading(true);
      const csrfToken = await ensureCsrfToken();
      const response = await axios.post(`${API_URL}/wt/api/auth/login/`, {
        username, password,
      }, {
        headers: { 'X-CSRFToken': csrfToken },
        withCredentials: true,
      });
      const data = response.data;
      if (data?.user) setUser(data.user);
      if (data?.token) {
        setToken(data.token);
        axios.defaults.headers.common['Authorization'] = `Token ${data.token}`;
      }
      return data;
    } catch (error) {
      throw error;
    } finally {
      setLoading(false);
    }
  };

  const register = async (userData) => {
    try {
      setLoading(true);
      const csrfToken = await ensureCsrfToken();
      const response = await axios.post(`${API_URL}/wt/api/auth/register/`, userData, {
        headers: { 'X-CSRFToken': csrfToken },
        withCredentials: true,
      });
      const data = response.data;
      if (data?.user) setUser(data.user);
      if (data?.token) {
        setToken(data.token);
        axios.defaults.headers.common['Authorization'] = `Token ${data.token}`;
      }
      return data;
    } catch (error) {
      throw error;
    } finally {
      setLoading(false);
    }
  };

  const logout = async () => {
    try {
      const csrfToken = await ensureCsrfToken();
      await axios.post(`${API_URL}/wt/api/auth/logout/`, {}, {
        headers: { 'X-CSRFToken': csrfToken },
        withCredentials: true,
      });
    } catch (error) {
      // Continue with logout even if the API call fails
    } finally {
      setToken(null);
      setUser(null);
      delete axios.defaults.headers.common['Authorization'];
      router.push('/auth/login');
    }
  };

  const updateProfile = async (userData) => {
    try {
      setLoading(true);
      const csrfToken = await ensureCsrfToken();
      const response = await axios.patch(`${API_URL}/wt/api/auth/user/update/`, userData, {
        headers: { 'X-CSRFToken': csrfToken },
        withCredentials: true,
      });
      setUser(response.data);
      return response.data;
    } catch (error) {
      throw error;
    } finally {
      setLoading(false);
    }
  };

  const resetPassword = async (email) => {
    try {
      setLoading(true);
      const csrfToken = await ensureCsrfToken();
      const response = await axios.post(`${API_URL}/wt/api/auth/password/reset/`, { email }, {
        headers: { 'X-CSRFToken': csrfToken },
        withCredentials: true,
      });
      return response.data;
    } catch (error) {
      throw error;
    } finally {
      setLoading(false);
    }
  };

  const confirmPasswordReset = async (uid, token, new_password1, new_password2) => {
    try {
      setLoading(true);
      const csrfToken = await ensureCsrfToken();
      const response = await axios.post(`${API_URL}/wt/api/auth/password/reset/confirm/`, {
        uid, token, new_password1, new_password2
      }, {
        headers: { 'X-CSRFToken': csrfToken },
        withCredentials: true,
      });
      return response.data;
    } catch (error) {
      throw error;
    } finally {
      setLoading(false);
    }
  };

  const verifyEmail = async (key) => {
    try {
      setLoading(true);
      const csrfToken = await ensureCsrfToken();
      const response = await axios.post(`${API_URL}/wt/api/auth/email/verify/`, { key }, {
        headers: { 'X-CSRFToken': csrfToken },
        withCredentials: true,
      });
      return response.data;
    } catch (error) {
      throw error;
    } finally {
      setLoading(false);
    }
  };

  const checkEmailVerificationStatus = async () => {
    try {
      setLoading(true);
      const response = await axios.get(`${API_URL}/wt/api/auth/email/verify/status/`, {
        withCredentials: true,
      });
      return response.data;
    } catch (error) {
      throw error;
    } finally {
      setLoading(false);
    }
  };

  const deleteAccount = async () => {
    try {
      setLoading(true);
      const csrfToken = await ensureCsrfToken();
      await axios.delete(`${API_URL}/wt/api/auth/user/delete/`, {
        headers: { 'X-CSRFToken': csrfToken },
        withCredentials: true,
      });
      setToken(null);
      setUser(null);
      delete axios.defaults.headers.common['Authorization'];
      router.push('/auth/login');
      return { success: true };
    } catch (error) {
      throw error;
    } finally {
      setLoading(false);
    }
  };

  return (
    <AuthContext.Provider
      value={{
        user,
        token,
        isAuthenticated: !!user,
        loading,
        login,
        register,
        logout,
        updateProfile,
        resetPassword,
        confirmPasswordReset,
        verifyEmail,
        checkEmailVerificationStatus,
        deleteAccount
      }}
    >
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = () => React.useContext(AuthContext);
