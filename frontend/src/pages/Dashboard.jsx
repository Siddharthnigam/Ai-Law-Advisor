import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { legalService } from '../services/legal';
import { FileText, Plus, Clock, CheckCircle, MessageCircle } from 'lucide-react';

const Dashboard = () => {
  const [dashboardData, setDashboardData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchDashboard = async () => {
      try {
        const data = await legalService.getDashboard();
        setDashboardData(data);
      } catch (error) {
        console.error('Failed to fetch dashboard:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchDashboard();
  }, []);

  if (loading) {
    return (
      <div className="flex justify-center items-center h-64">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600"></div>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      {/* Welcome Section */}
      <div className="bg-white rounded-lg shadow p-6">
        <h1 className="text-2xl font-bold text-gray-900 mb-2">
          Welcome back, {dashboardData?.user_info?.username}!
        </h1>
        <p className="text-gray-600">
          Member since {dashboardData?.user_info?.member_since}
        </p>
      </div>

      {/* Stats Cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="bg-white rounded-lg shadow p-6">
          <div className="flex items-center">
            <FileText className="h-8 w-8 text-blue-600" />
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-600">Total Queries</p>
              <p className="text-2xl font-bold text-gray-900">
                {dashboardData?.statistics?.total_queries || 0}
              </p>
            </div>
          </div>
        </div>

        <div className="bg-white rounded-lg shadow p-6">
          <div className="flex items-center">
            <Clock className="h-8 w-8 text-yellow-600" />
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-600">Pending</p>
              <p className="text-2xl font-bold text-gray-900">
                {dashboardData?.statistics?.pending_queries || 0}
              </p>
            </div>
          </div>
        </div>

        <div className="bg-white rounded-lg shadow p-6">
          <div className="flex items-center">
            <CheckCircle className="h-8 w-8 text-green-600" />
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-600">Completed</p>
              <p className="text-2xl font-bold text-gray-900">
                {dashboardData?.statistics?.completed_queries || 0}
              </p>
            </div>
          </div>
        </div>
      </div>

      {/* Quick Actions */}
      <div className="bg-white rounded-lg shadow p-6">
        <h2 className="text-lg font-semibold text-gray-900 mb-4">Quick Actions</h2>
        <div className="flex space-x-4">
          <Link
            to="/chat"
            className="inline-flex items-center px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700"
          >
            <MessageCircle className="h-4 w-4 mr-2" />
            Start Chat
          </Link>
          <Link
            to="/submit-query"
            className="inline-flex items-center px-4 py-2 bg-gray-100 text-gray-700 rounded-md hover:bg-gray-200"
          >
            <Plus className="h-4 w-4 mr-2" />
            Submit Query
          </Link>
        </div>
      </div>

      {/* Recent Queries */}
      <div className="bg-white rounded-lg shadow p-6">
        <h2 className="text-lg font-semibold text-gray-900 mb-4">Recent Queries</h2>
        {dashboardData?.recent_queries?.length > 0 ? (
          <div className="space-y-4">
            {dashboardData.recent_queries.map((query) => (
              <div key={query.id} className="border-l-4 border-blue-500 pl-4">
                <h3 className="font-medium text-gray-900">{query.title}</h3>
                <p className="text-sm text-gray-600 mt-1">
                  Status: <span className="capitalize">{query.status.toLowerCase()}</span>
                </p>
                <p className="text-xs text-gray-500 mt-1">
                  {new Date(query.created_at).toLocaleDateString()}
                </p>
              </div>
            ))}
          </div>
        ) : (
          <p className="text-gray-500">No queries yet. Submit your first query to get started!</p>
        )}
      </div>
    </div>
  );
};

export default Dashboard;