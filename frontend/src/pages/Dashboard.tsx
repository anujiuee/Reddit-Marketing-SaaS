import React from 'react';
import { Target, MessageCircle, TrendingUp, Users } from 'lucide-react';

const Dashboard: React.FC = () => {
  const stats = [
    {
      name: 'Active Campaigns',
      value: '3',
      change: '+12%',
      changeType: 'increase',
      icon: Target,
    },
    {
      name: 'Comments Generated',
      value: '142',
      change: '+8%',
      changeType: 'increase',
      icon: MessageCircle,
    },
    {
      name: 'Engagement Rate',
      value: '24%',
      change: '+2.1%',
      changeType: 'increase',
      icon: TrendingUp,
    },
    {
      name: 'Subreddits Monitored',
      value: '18',
      change: '+3',
      changeType: 'increase',
      icon: Users,
    },
  ];

  return (
    <div>
      <div className="mb-8">
        <h1 className="text-2xl font-bold text-gray-900">Dashboard</h1>
        <p className="mt-2 text-gray-600">Welcome to your Reddit Marketing dashboard</p>
      </div>

      {/* Stats */}
      <div className="grid grid-cols-1 gap-6 mb-8 sm:grid-cols-2 lg:grid-cols-4">
        {stats.map((stat) => {
          const Icon = stat.icon;
          return (
            <div key={stat.name} className="p-6 bg-white rounded-lg shadow">
              <div className="flex items-center">
                <div className="flex-shrink-0">
                  <Icon className="w-8 h-8 text-brand-primary" />
                </div>
                <div className="ml-4">
                  <p className="text-sm font-medium text-gray-500">{stat.name}</p>
                  <div className="flex items-baseline">
                    <p className="text-2xl font-semibold text-gray-900">{stat.value}</p>
                    <p className="ml-2 text-sm font-medium text-green-600">{stat.change}</p>
                  </div>
                </div>
              </div>
            </div>
          );
        })}
      </div>

      {/* Recent Activity */}
      <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
        <div className="p-6 bg-white rounded-lg shadow">
          <h3 className="text-lg font-medium text-gray-900 mb-4">Recent Campaigns</h3>
          <div className="space-y-3">
            {[
              { name: 'SaaS Launch Campaign', status: 'Active', comments: 23 },
              { name: 'Product Hunt Promotion', status: 'Paused', comments: 45 },
              { name: 'Tech Startup Outreach', status: 'Active', comments: 12 },
            ].map((campaign, index) => (
              <div key={index} className="flex items-center justify-between p-3 border rounded-md">
                <div>
                  <p className="font-medium text-gray-900">{campaign.name}</p>
                  <p className="text-sm text-gray-500">{campaign.comments} comments generated</p>
                </div>
                <span className={`px-2 py-1 text-xs font-medium rounded-full ${
                  campaign.status === 'Active' 
                    ? 'bg-green-100 text-green-800' 
                    : 'bg-yellow-100 text-yellow-800'
                }`}>
                  {campaign.status}
                </span>
              </div>
            ))}
          </div>
        </div>

        <div className="p-6 bg-white rounded-lg shadow">
          <h3 className="text-lg font-medium text-gray-900 mb-4">Top Performing Posts</h3>
          <div className="space-y-3">
            {[
              { title: 'Looking for SaaS alternatives...', subreddit: 'r/entrepreneur', score: 156 },
              { title: 'What tools do you use for...', subreddit: 'r/startups', score: 89 },
              { title: 'Need recommendations for...', subreddit: 'r/smallbusiness', score: 67 },
            ].map((post, index) => (
              <div key={index} className="p-3 border rounded-md">
                <p className="font-medium text-gray-900 text-sm">{post.title}</p>
                <div className="flex items-center justify-between mt-1">
                  <p className="text-xs text-gray-500">{post.subreddit}</p>
                  <p className="text-xs font-medium text-brand-primary">{post.score} upvotes</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard; 