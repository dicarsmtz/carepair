import axios from 'axios';
import type { CreateRepairOrderDTO } from '../types';

let accessToken: string | null = null;

const api = axios.create({
  baseURL: 'http://localhost:8000/api',
  withCredentials: true,
});

api.interceptors.request.use(
  (config) => {
    if (accessToken) {
      config.headers['Authorization'] = `Bearer ${accessToken}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

api.interceptors.response.use(
  (response) => response,
  async (error) => {
    const originalRequest = error.config;
    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true;

      try {
        const refreshRes = await api.post(
          'auth/refresh', {},
          { withCredentials: true }
        );

        accessToken = refreshRes.data.access_token;

        originalRequest.headers['Authorization'] = `Bearer ${accessToken}`;
        return api(originalRequest);
      } catch (err) {
        return Promise.reject(err);
      }
    }
    return Promise.reject(error);
  }
);

export const loginUser = async (email: string, password: string) => {
  try {
    const response = await api.post('/auth/login', { email, password });
    accessToken = response.data.access_token;
    return response.data;
  } catch (err) {
    console.error('Error logging in', err);
    throw err;
  }
};

export const registerUser = async (userData: any) => {
  try {
    const response = await api.post('/auth/register', userData);
    return response.data;
  } catch (err) {
    console.error('Error registering user', err);
    throw err;
  }
};

export const createRepairOrder = async (repairData: CreateRepairOrderDTO) => {
  try {
    const response = await api.post('/repair-orders', repairData);
    return response.data;
  } catch (err) {
    console.error('Error creating repair order', err);
    throw err;
  }
};

export const getRepairOrders = async (filters: any) => {
  try {
    Object.keys(filters).forEach(key => {
      if (filters[key] === undefined || filters[key] === '') {
          delete filters[key];
      }
    });
    filters.page = filters.page || 1;
    filters.limit = filters.limit || 10;
    const response = await api.get('/repair-orders', { params: filters });
    return response.data;
  } catch (err) {
    console.error('Error fetching repair orders', err);
    throw err;
  }
};

export const logoutUser = async () => {
  try {
    await api.post('/auth/logout', {}, { withCredentials: true });

    accessToken = null;

    localStorage.removeItem('user');

    window.location.href = '/login';
  } catch (err) {
    console.error('Logout failed', err);
  }
};