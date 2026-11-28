import React, { useState } from 'react';
import { Plus, Play, Pause, Trash2, Edit3 } from 'lucide-react';

const Campaigns: React.FC = () => {
  const [campaigns] = useState([
    {
      id: 1,
      name: 'SaaS Launch Campaign',
      description: 'Promote our new SaaS product in relevant subreddits',
      targetUrl: 'https://mywebsite.com',
      keywords: ['SaaS', 'productivity', 'startup', 'automation'],
      status: 'active',
      createdAt: '2024-01-15',
      commentsGenerated: 23,
      engagement: 15.2,
    },
    {
      id: 2,
      name: 'Product Hunt Promotion',
      description: 'Drive traffic for Product Hunt launch',
      targetUrl: 'https://producthunt.com/posts/myapp',
      keywords: ['Product Hunt', 'launch', 'tech', 'startup'],
      status: 'paused',
      createdAt: '2024-01-10',
      commentsGenerated: 45,
      engagement: 12.8,
    },
    {
      id: 3,
      name: 'Tech Startup Outreach',
      description: 'Engage with tech startup communities',
      targetUrl: 'https://mywebsite.com/solutions',
      keywords: ['startup', 'technology', 'innovation', 'entrepreneur'],
      status: 'active',
      createdAt: '2024-01-20',
      commentsGenerated: 12,
      engagement: 18.5,
    },
  ]);

  const [showCreateModal, setShowCreateModal] = useState(false);

  return (
    <div>
      <div className="flex items-center justify-between mb-8">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">Campaigns</h1>
          <p className="mt-2 text-gray-600">Manage your Reddit marketing campaigns</p>
        </div>
        <button
          onClick={() => setShowCreateModal(true)}
          className="flex items-center px-4 py-2 text-sm font-medium text-white bg-brand-primary rounded-lg hover:bg-blue-700"
        >
          <Plus className="w-4 h-4 mr-2" />
          New Campaign
        </button>
      </div>

      {/* Campaigns Grid */}
      <div className="grid gap-6">
        {campaigns.map((campaign) => (
          <div key={campaign.id} className="p-6 bg-white rounded-lg shadow">
            <div className="flex items-start justify-between">
              <div className="flex-1">
                <div className="flex items-center gap-3 mb-2">
                  <h3 className="text-lg font-semibold text-gray-900">{campaign.name}</h3>
                  <span className={`px-2 py-1 text-xs font-medium rounded-full ${
                    campaign.status === 'active' 
                      ? 'bg-green-100 text-green-800' 
                      : 'bg-yellow-100 text-yellow-800'
                  }`}>
                    {campaign.status}
                  </span>
                </div>
                <p className="text-gray-600 mb-3">{campaign.description}</p>
                <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-4">
                  <div>
                    <p className="text-sm font-medium text-gray-500">Target URL</p>
                    <p className="text-sm text-brand-primary truncate">{campaign.targetUrl}</p>
                  </div>
                  <div>
                    <p className="text-sm font-medium text-gray-500">Comments Generated</p>
                    <p className="text-sm text-gray-900">{campaign.commentsGenerated}</p>
                  </div>
                  <div>
                    <p className="text-sm font-medium text-gray-500">Engagement Rate</p>
                    <p className="text-sm text-gray-900">{campaign.engagement}%</p>
                  </div>
                </div>
                <div>
                  <p className="text-sm font-medium text-gray-500 mb-2">Keywords</p>
                  <div className="flex flex-wrap gap-2">
                    {campaign.keywords.map((keyword, index) => (
                      <span 
                        key={index}
                        className="px-2 py-1 text-xs bg-gray-100 text-gray-700 rounded-md"
                      >
                        {keyword}
                      </span>
                    ))}
                  </div>
                </div>
              </div>
              <div className="flex items-center gap-2 ml-4">
                <button className="p-2 text-gray-400 hover:text-brand-primary">
                  <Edit3 className="w-4 h-4" />
                </button>
                <button className="p-2 text-gray-400 hover:text-green-600">
                  {campaign.status === 'active' ? (
                    <Pause className="w-4 h-4" />
                  ) : (
                    <Play className="w-4 h-4" />
                  )}
                </button>
                <button className="p-2 text-gray-400 hover:text-red-600">
                  <Trash2 className="w-4 h-4" />
                </button>
              </div>
            </div>
          </div>
        ))}
      </div>

      {/* Create Campaign Modal */}
      {showCreateModal && (
        <div className="fixed inset-0 z-50 overflow-y-auto">
          <div className="flex items-center justify-center min-h-screen px-4">
            <div className="fixed inset-0 bg-black bg-opacity-25" onClick={() => setShowCreateModal(false)} />
            <div className="relative bg-white rounded-lg shadow-xl max-w-md w-full p-6">
              <h3 className="text-lg font-semibold text-gray-900 mb-4">Create New Campaign</h3>
              <div className="space-y-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">Campaign Name</label>
                  <input 
                    type="text" 
                    className="w-full border border-gray-300 rounded-md px-3 py-2"
                    placeholder="Enter campaign name"
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">Description</label>
                  <textarea 
                    className="w-full border border-gray-300 rounded-md px-3 py-2"
                    rows={3}
                    placeholder="Describe your campaign"
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">Target URL</label>
                  <input 
                    type="url" 
                    className="w-full border border-gray-300 rounded-md px-3 py-2"
                    placeholder="https://your-website.com"
                  />
                </div>
              </div>
              <div className="flex justify-end gap-3 mt-6">
                <button 
                  onClick={() => setShowCreateModal(false)}
                  className="px-4 py-2 text-sm font-medium text-gray-700 bg-gray-100 rounded-md hover:bg-gray-200"
                >
                  Cancel
                </button>
                <button className="px-4 py-2 text-sm font-medium text-white bg-brand-primary rounded-md hover:bg-blue-700">
                  Create Campaign
                </button>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default Campaigns; 