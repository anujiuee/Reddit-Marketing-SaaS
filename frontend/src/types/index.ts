export interface Campaign {
  id: number;
  name: string;
  description: string;
  targetUrl: string;
  keywords: string[];
  status: 'active' | 'paused' | 'completed';
  createdAt: string;
  commentsGenerated: number;
  engagement: number;
}

export interface RedditPost {
  id: string;
  title: string;
  content: string;
  subreddit: string;
  author: string;
  score: number;
  comments: number;
  created: string;
  sentiment: 'positive' | 'negative' | 'neutral';
  relevanceScore: number;
  url?: string;
}

export interface AIComment {
  id: string;
  content: string;
  strategy: 'educational' | 'promotional' | 'counter_negative' | 'supportive' | 'question_based';
  sentimentTarget: 'positive' | 'negative' | 'neutral';
  posted: boolean;
  redditCommentId?: string;
  createdAt: string;
  postedAt?: string;
  postId: string;
  campaignId: number;
}

export interface KeywordExtraction {
  keywords: string[];
  url?: string;
  contentLength: number;
  method: 'keybert' | 'openai' | 'hybrid';
  context?: string;
}

export interface RedditAccount {
  id: number;
  username: string;
  isActive: boolean;
  karma: number;
  accountAgeDays: number;
  lastUsed?: string;
} 