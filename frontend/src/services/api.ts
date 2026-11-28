import axios from 'axios';
import { Campaign, RedditPost, AIComment, KeywordExtraction } from '../types';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Campaign APIs
export const campaignApi = {
  getAll: (): Promise<Campaign[]> => api.get('/campaigns').then(res => res.data),
  getById: (id: number): Promise<Campaign> => api.get(`/campaigns/${id}`).then(res => res.data),
  create: (campaign: Omit<Campaign, 'id' | 'createdAt' | 'commentsGenerated' | 'engagement'>): Promise<Campaign> => 
    api.post('/campaigns', campaign).then(res => res.data),
  update: (id: number, campaign: Partial<Campaign>): Promise<Campaign> => 
    api.put(`/campaigns/${id}`, campaign).then(res => res.data),
  delete: (id: number): Promise<void> => api.delete(`/campaigns/${id}`),
};

// Keyword APIs
export const keywordApi = {
  extractFromUrl: (url: string, method: 'keybert' | 'openai' | 'hybrid' = 'hybrid'): Promise<KeywordExtraction> =>
    api.post('/keywords/extract', { url, method }).then(res => res.data),
  extractFromText: (text: string, context: string = '', method: 'keybert' | 'openai' | 'hybrid' = 'hybrid'): Promise<KeywordExtraction> =>
    api.post('/keywords/extract', { text, context, method }).then(res => res.data),
};

// Reddit APIs
export const redditApi = {
  searchPosts: (keywords: string[], subreddits?: string[], sort: string = 'new', limit: number = 50): Promise<RedditPost[]> =>
    api.post('/reddit/search', { keywords, subreddits, sort, limit }).then(res => res.data),
  getPostComments: (postId: string, limit: number = 50): Promise<any[]> =>
    api.get(`/reddit/posts/${postId}/comments`, { params: { limit } }).then(res => res.data),
};

// Comment APIs
export const commentApi = {
  generate: (postData: RedditPost, businessInfo: any, strategy?: string): Promise<AIComment> =>
    api.post('/comments/generate', { postData, businessInfo, strategy }).then(res => res.data),
  getAll: (): Promise<AIComment[]> => api.get('/comments').then(res => res.data),
  post: (commentId: string, postId: string): Promise<any> =>
    api.post(`/comments/${commentId}/post`, { postId }).then(res => res.data),
};

// Analytics APIs
export const analyticsApi = {
  getDashboardStats: (): Promise<any> => api.get('/analytics/dashboard').then(res => res.data),
  getCampaignPerformance: (campaignId?: number): Promise<any> => 
    api.get('/analytics/campaigns', { params: { campaignId } }).then(res => res.data),
  getEngagementTrends: (period: string = '7d'): Promise<any> =>
    api.get('/analytics/engagement', { params: { period } }).then(res => res.data),
};

export default api; 