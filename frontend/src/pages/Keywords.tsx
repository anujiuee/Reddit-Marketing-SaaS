import React, { useState } from 'react';
import { Search, Globe, FileText, Download, RefreshCw } from 'lucide-react';
import { keywordApi } from '../services/api';
import { KeywordExtraction } from '../types';

const Keywords: React.FC = () => {
  const [extractionMethod, setExtractionMethod] = useState<'url' | 'text'>('url');
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [extractedKeywords, setExtractedKeywords] = useState<string[]>([]);
  const [error, setError] = useState<string>('');

  const handleExtractKeywords = async () => {
    if (!inputValue.trim()) {
      setError('Please enter a URL or text content');
      return;
    }

    setIsLoading(true);
    setError('');
    
    try {
      let result: KeywordExtraction;
      
      if (extractionMethod === 'url') {
        result = await keywordApi.extractFromUrl(inputValue, 'hybrid');
      } else {
        result = await keywordApi.extractFromText(inputValue, '', 'hybrid');
      }
      
      setExtractedKeywords(result.keywords);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to extract keywords. Please try again.');
      console.error('Keyword extraction error:', err);
    } finally {
      setIsLoading(false);
    }
  };

  const recentExtractions = [
    {
      source: 'https://mywebsite.com',
      method: 'hybrid',
      keywords: 15,
      date: '2024-01-20',
    },
    {
      source: 'Product Requirements Document',
      method: 'openai',
      keywords: 23,
      date: '2024-01-19',
    },
    {
      source: 'https://competitor.com',
      method: 'keybert',
      keywords: 18,
      date: '2024-01-18',
    },
  ];

  return (
    <div>
      <div className="mb-8">
        <h1 className="text-2xl font-bold text-gray-900">Keyword Extraction</h1>
        <p className="mt-2 text-gray-600">Extract relevant keywords from websites or documents</p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Extraction Form */}
        <div className="lg:col-span-2">
          <div className="p-6 bg-white rounded-lg shadow">
            <h3 className="text-lg font-semibold text-gray-900 mb-4">Extract Keywords</h3>
            
            {/* Method Selection */}
            <div className="flex space-x-4 mb-6">
              <button
                onClick={() => setExtractionMethod('url')}
                className={`flex items-center px-4 py-2 rounded-md text-sm font-medium ${
                  extractionMethod === 'url'
                    ? 'bg-brand-primary text-white'
                    : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
                }`}
              >
                <Globe className="w-4 h-4 mr-2" />
                From URL
              </button>
              <button
                onClick={() => setExtractionMethod('text')}
                className={`flex items-center px-4 py-2 rounded-md text-sm font-medium ${
                  extractionMethod === 'text'
                    ? 'bg-brand-primary text-white'
                    : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
                }`}
              >
                <FileText className="w-4 h-4 mr-2" />
                From Text
              </button>
            </div>

            {/* Input */}
            <div className="mb-4">
              <label className="block text-sm font-medium text-gray-700 mb-2">
                {extractionMethod === 'url' ? 'Website URL' : 'Text Content'}
              </label>
              {extractionMethod === 'url' ? (
                <input
                  type="url"
                  value={inputValue}
                  onChange={(e) => setInputValue(e.target.value)}
                  className="w-full border border-gray-300 rounded-md px-3 py-2"
                  placeholder="https://your-website.com"
                />
              ) : (
                <textarea
                  value={inputValue}
                  onChange={(e) => setInputValue(e.target.value)}
                  className="w-full border border-gray-300 rounded-md px-3 py-2"
                  rows={6}
                  placeholder="Paste your text content here..."
                />
              )}
            </div>

            {/* Error Message */}
            {error && (
              <div className="mb-4 p-3 bg-red-100 border border-red-300 text-red-700 rounded-md">
                {error}
              </div>
            )}

            {/* Extract Button */}
            <button
              onClick={handleExtractKeywords}
              disabled={!inputValue || isLoading}
              className="flex items-center px-6 py-2 bg-brand-primary text-white rounded-md hover:bg-blue-700 disabled:bg-gray-300 disabled:cursor-not-allowed"
            >
              {isLoading ? (
                <RefreshCw className="w-4 h-4 mr-2 animate-spin" />
              ) : (
                <Search className="w-4 h-4 mr-2" />
              )}
              {isLoading ? 'Extracting...' : 'Extract Keywords'}
            </button>

            {/* Results */}
            {extractedKeywords.length > 0 && (
              <div className="mt-6">
                <div className="flex items-center justify-between mb-4">
                  <h4 className="text-lg font-medium text-gray-900">
                    Extracted Keywords ({extractedKeywords.length})
                  </h4>
                  <button className="flex items-center px-3 py-1 text-sm text-brand-primary hover:bg-blue-50 rounded-md">
                    <Download className="w-4 h-4 mr-1" />
                    Export
                  </button>
                </div>
                <div className="flex flex-wrap gap-2">
                  {extractedKeywords.map((keyword, index) => (
                    <span
                      key={index}
                      className="px-3 py-1 bg-brand-primary bg-opacity-10 text-brand-primary rounded-full text-sm cursor-pointer hover:bg-opacity-20"
                    >
                      {keyword}
                    </span>
                  ))}
                </div>
              </div>
            )}
          </div>
        </div>

        {/* Recent Extractions */}
        <div>
          <div className="p-6 bg-white rounded-lg shadow">
            <h3 className="text-lg font-semibold text-gray-900 mb-4">Recent Extractions</h3>
            <div className="space-y-4">
              {recentExtractions.map((extraction, index) => (
                <div key={index} className="p-3 border border-gray-200 rounded-md">
                  <p className="font-medium text-gray-900 text-sm truncate">
                    {extraction.source}
                  </p>
                  <div className="flex items-center justify-between mt-2">
                    <span className="text-xs bg-gray-100 text-gray-600 px-2 py-1 rounded">
                      {extraction.method}
                    </span>
                    <span className="text-xs text-gray-500">
                      {extraction.keywords} keywords
                    </span>
                  </div>
                  <p className="text-xs text-gray-400 mt-1">{extraction.date}</p>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Keywords; 