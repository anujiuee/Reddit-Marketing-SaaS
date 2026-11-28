import React, { useState } from 'react';
import { Search, MessageCircle, ExternalLink, Heart, MessageSquare, TrendingUp } from 'lucide-react';
import { redditApi } from '../services/api';
import { RedditPost } from '../types';

const Reddit: React.FC = () => {
  const [searchKeywords, setSearchKeywords] = useState('');
  const [selectedSubreddits, setSelectedSubreddits] = useState<string[]>([]);
  const [searchResults, setSearchResults] = useState<RedditPost[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string>('');

  const popularSubreddits = [
    'entrepreneur', 'startups', 'smallbusiness', 'SaaS', 'marketing',
    'digitalnomad', 'webdev', 'programming', 'technology', 'business'
  ];

  const handleSearch = async () => {
    if (!searchKeywords.trim()) {
      setError('Please enter keywords to search for');
      return;
    }

    setIsLoading(true);
    setError('');
    
    try {
      const keywords = searchKeywords.split(',').map(k => k.trim()).filter(k => k);
      const subreddits = selectedSubreddits.length > 0 ? selectedSubreddits : undefined;
      
      const results = await redditApi.searchPosts(keywords, subreddits, 'new', 50);
      setSearchResults(results);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to search Reddit. Please try again.');
      console.error('Reddit search error:', err);
    } finally {
      setIsLoading(false);
    }
  };

  const generateComment = async (postId: string) => {
    // This would call the AI comment generation API
    console.log('Generating comment for post:', postId);
    // TODO: Implement comment generation API call
  };

  const getSentimentColor = (sentiment: string) => {
    switch (sentiment) {
      case 'positive': return 'text-green-600 bg-green-100';
      case 'negative': return 'text-red-600 bg-red-100';
      default: return 'text-gray-600 bg-gray-100';
    }
  };

  return (
    <div>
      <div className="mb-8">
        <h1 className="text-2xl font-bold text-gray-900">Reddit Search & Engagement</h1>
        <p className="mt-2 text-gray-600">Find relevant Reddit posts and generate AI comments</p>
      </div>

      {/* Search Form */}
      <div className="p-6 bg-white rounded-lg shadow mb-6">
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
          <div className="lg:col-span-2">
            <label className="block text-sm font-medium text-gray-700 mb-2">Keywords</label>
            <input
              type="text"
              value={searchKeywords}
              onChange={(e) => setSearchKeywords(e.target.value)}
              className="w-full border border-gray-300 rounded-md px-3 py-2"
              placeholder="Enter keywords separated by commas..."
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">Subreddits</label>
            <select 
              multiple
              value={selectedSubreddits}
              onChange={(e) => setSelectedSubreddits(Array.from(e.target.selectedOptions, (option: any) => option.value))}
              className="w-full border border-gray-300 rounded-md px-3 py-2"
            >
              {popularSubreddits.map((subreddit) => (
                <option key={subreddit} value={subreddit}>
                  r/{subreddit}
                </option>
              ))}
            </select>
          </div>
        </div>
        
        {/* Error Message */}
        {error && (
          <div className="mt-4 p-3 bg-red-100 border border-red-300 text-red-700 rounded-md">
            {error}
          </div>
        )}
        
        <div className="mt-4">
          <button
            onClick={handleSearch}
            disabled={isLoading}
            className="flex items-center px-6 py-2 bg-brand-primary text-white rounded-md hover:bg-blue-700 disabled:bg-gray-300 disabled:cursor-not-allowed"
          >
            <Search className="w-4 h-4 mr-2" />
            {isLoading ? 'Searching...' : 'Search Reddit'}
          </button>
        </div>
      </div>

      {/* Search Results */}
      {searchResults.length > 0 && (
        <div className="space-y-4">
          {searchResults.map((post) => (
            <div key={post.id} className="p-6 bg-white rounded-lg shadow">
              <div className="flex items-start justify-between mb-4">
                <div className="flex-1">
                  <div className="flex items-center gap-2 mb-2">
                    <h3 className="text-lg font-semibold text-gray-900">{post.title}</h3>
                    <span className={`px-2 py-1 text-xs font-medium rounded-full ${getSentimentColor(post.sentiment)}`}>
                      {post.sentiment}
                    </span>
                  </div>
                  <p className="text-gray-600 mb-3">{post.content}</p>
                  <div className="flex items-center gap-4 text-sm text-gray-500">
                    <span>r/{post.subreddit}</span>
                    <span>by u/{post.author}</span>
                    <span>{post.created}</span>
                  </div>
                </div>
                <div className="text-right">
                  <div className="text-sm font-medium text-brand-primary mb-1">
                    Relevance: {post.relevanceScore}%
                  </div>
                  <button
                    onClick={() => generateComment(post.id)}
                    className="flex items-center px-3 py-1 text-sm bg-brand-primary text-white rounded-md hover:bg-blue-700"
                  >
                    <MessageCircle className="w-4 h-4 mr-1" />
                    Generate Comment
                  </button>
                </div>
              </div>
              
              <div className="flex items-center justify-between pt-4 border-t border-gray-200">
                <div className="flex items-center gap-4">
                  <div className="flex items-center gap-1">
                    <Heart className="w-4 h-4 text-gray-400" />
                    <span className="text-sm text-gray-600">{post.score}</span>
                  </div>
                  <div className="flex items-center gap-1">
                    <MessageSquare className="w-4 h-4 text-gray-400" />
                    <span className="text-sm text-gray-600">{post.comments}</span>
                  </div>
                  <div className="flex items-center gap-1">
                    <TrendingUp className="w-4 h-4 text-gray-400" />
                    <span className="text-sm text-gray-600">Trending</span>
                  </div>
                </div>
                <a
                  href={`https://reddit.com/r/${post.subreddit}/comments/${post.id}`}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="flex items-center gap-1 text-sm text-brand-primary hover:text-blue-700"
                >
                  <ExternalLink className="w-4 h-4" />
                  View on Reddit
                </a>
              </div>
            </div>
          ))}
        </div>
      )}

      {/* No Results Message */}
      {!isLoading && searchResults.length === 0 && searchKeywords && (
        <div className="text-center py-12">
          <p className="text-gray-500">No posts found. Try different keywords or subreddits.</p>
        </div>
      )}
    </div>
  );
};

export default Reddit; 