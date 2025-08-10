import api from './api';

export const legalService = {
  // Get legal categories
  getCategories: async () => {
    const response = await api.get('/categories/');
    return response.data;
  },

  // Get legal sections
  getSections: async (categoryId = null) => {
    const url = categoryId ? `/sections/?category=${categoryId}` : '/sections/';
    const response = await api.get(url);
    return response.data;
  },

  // Submit legal query
  submitQuery: async (queryData) => {
    const response = await api.post('/submit-query/', queryData);
    return response.data;
  },

  // Get user queries
  getUserQueries: async () => {
    const response = await api.get('/queries/');
    return response.data;
  },

  // Get user dashboard
  getDashboard: async () => {
    const response = await api.get('/dashboard/');
    return response.data;
  },

  // Submit feedback
  submitFeedback: async (adviceId, feedbackData) => {
    const response = await api.post(`/advice/${adviceId}/feedback/`, feedbackData);
    return response.data;
  },

  // Health check
  healthCheck: async () => {
    const response = await api.get('/health/');
    return response.data;
  }
};