import React from 'react';
import { TrendingUp, TrendingDown, MessageCircle, Target, Users, Activity } from 'lucide-react';

const Analytics: React.FC = () => {
  const metrics = [
    {
      name: 'Total Comments',
      value: '1,234',
      change: '+12.5%',
      changeType: 'increase',
      icon: MessageCircle,
    },
    {
      name: 'Engagement Rate',
      value: '18.3%',
      change: '+2.1%',
      changeType: 'increase',
      icon: TrendingUp,
    },
    {
      name: 'Active Campaigns',
      value: '8',
      change: '-1',
      changeType: 'decrease',
      icon: Target,
    },
    {
      name: 'Reach',
      value: '45.2K',
      change: '+8.2%',
      changeType: 'increase',
      icon: Users,
    },
  ];

  const topSubreddits = [
    { name: 'r/entrepreneur', comments: 45, engagement: '22.3%' },
    { name: 'r/startups', comments: 38, engagement: '19.8%' },
    { name: 'r/smallbusiness', comments: 29, engagement: '16.4%' },
    { name: 'r/SaaS', comments: 23, engagement: '15.1%' },
    { name: 'r/marketing', comments: 18, engagement: '12.7%' },
  ];

  const recentActivity = [
    {
      action: 'Comment posted',
      target: 'r/entrepreneur - "Looking for SaaS alternatives"',
      time: '2 minutes ago',
      status: 'success',
    },
    {
      action: 'Campaign paused',
      target: 'Product Hunt Promotion',
      time: '1 hour ago',
      status: 'warning',
    },
    {
      action: 'Keywords extracted',
      target: 'competitor-analysis.com',
      time: '3 hours ago',
      status: 'success',
    },
    {
      action: 'Comment generated',
      target: 'r/startups - "Best marketing tools?"',
      time: '5 hours ago',
      status: 'success',
    },
  ];

  return (
    <div>
      <div className="mb-8">
        <h1 className="text-2xl font-bold text-gray-900">Analytics</h1>
        <p className="mt-2 text-gray-600">Monitor your Reddit marketing performance</p>
      </div>

      {/* Metrics Grid */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
        {metrics.map((metric) => {
          const Icon = metric.icon;
          return (
            <div key={metric.name} className="p-6 bg-white rounded-lg shadow">
              <div className="flex items-center">
                <div className="flex-shrink-0">
                  <Icon className="w-8 h-8 text-brand-primary" />
                </div>
                <div className="ml-4">
                  <p className="text-sm font-medium text-gray-500">{metric.name}</p>
                  <div className="flex items-baseline">
                    <p className="text-2xl font-semibold text-gray-900">{metric.value}</p>
                    <p className={`ml-2 text-sm font-medium ${
                      metric.changeType === 'increase' ? 'text-green-600' : 'text-red-600'
                    }`}>
                      {metric.changeType === 'increase' ? (
                        <TrendingUp className="inline w-3 h-3 mr-1" />
                      ) : (
                        <TrendingDown className="inline w-3 h-3 mr-1" />
                      )}
                      {metric.change}
                    </p>
                  </div>
                </div>
              </div>
            </div>
          );
        })}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Performance Chart Placeholder */}
        <div className="p-6 bg-white rounded-lg shadow">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Comment Performance</h3>
          <div className="h-64 bg-gray-50 rounded-lg flex items-center justify-center">
            <div className="text-center">
              <Activity className="w-12 h-12 text-gray-400 mx-auto mb-2" />
              <p className="text-gray-500">Chart visualization would go here</p>
              <p className="text-sm text-gray-400">Shows comment engagement over time</p>
            </div>
          </div>
        </div>

        {/* Top Subreddits */}
        <div className="p-6 bg-white rounded-lg shadow">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Top Performing Subreddits</h3>
          <div className="space-y-4">
            {topSubreddits.map((subreddit, index) => (
              <div key={index} className="flex items-center justify-between">
                <div>
                  <p className="font-medium text-gray-900">{subreddit.name}</p>
                  <p className="text-sm text-gray-500">{subreddit.comments} comments</p>
                </div>
                <div className="text-right">
                  <p className="font-medium text-brand-primary">{subreddit.engagement}</p>
                  <p className="text-sm text-gray-500">engagement</p>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Engagement Trends Placeholder */}
        <div className="p-6 bg-white rounded-lg shadow">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Engagement Trends</h3>
          <div className="h-64 bg-gray-50 rounded-lg flex items-center justify-center">
            <div className="text-center">
              <TrendingUp className="w-12 h-12 text-gray-400 mx-auto mb-2" />
              <p className="text-gray-500">Engagement trend chart</p>
              <p className="text-sm text-gray-400">Shows upvotes, replies, and reach</p>
            </div>
          </div>
        </div>

        {/* Recent Activity */}
        <div className="p-6 bg-white rounded-lg shadow">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Recent Activity</h3>
          <div className="space-y-4">
            {recentActivity.map((activity, index) => (
              <div key={index} className="flex items-start gap-3">
                <div className={`w-2 h-2 rounded-full mt-2 ${
                  activity.status === 'success' ? 'bg-green-500' : 
                  activity.status === 'warning' ? 'bg-yellow-500' : 'bg-gray-500'
                }`} />
                <div className="flex-1">
                  <p className="text-sm font-medium text-gray-900">{activity.action}</p>
                  <p className="text-sm text-gray-600">{activity.target}</p>
                  <p className="text-xs text-gray-400">{activity.time}</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};

export default Analytics; 