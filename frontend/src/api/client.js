import axios from 'axios';

const api = axios.create({
  baseURL: 'http://localhost:8000/api/v1/',
});

// Attach access token to every outgoing request
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Catch 401s, try to refresh, retry the original request once
api.interceptors.response.use(
  (response) => response,  // success — pass through untouched
  async (error) => {
    const originalRequest = error.config;

    // Only attempt refresh once per request, and only on 401
    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true;  // prevents infinite retry loops

      const refreshToken = localStorage.getItem('refresh_token');
      if (!refreshToken) {
        // No refresh token at all — force back to login
        window.location.href = '/';
        return Promise.reject(error);
      }

      try {
        const res = await axios.post('http://localhost:8000/api/token/refresh/', {
          refresh: refreshToken,
        });
        localStorage.setItem('access_token', res.data.access);

        // Update the failed request with the new token and retry it
        originalRequest.headers.Authorization = `Bearer ${res.data.access}`;
        return api(originalRequest);

      } catch (refreshError) {
        // Refresh token itself is invalid/expired — must log in again
        localStorage.removeItem('access_token');
        localStorage.removeItem('refresh_token');
        window.location.href = '/';
        return Promise.reject(refreshError);
      }
    }

    return Promise.reject(error);
  }
);

export default api;