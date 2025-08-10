import React from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { Scale, Users, BookOpen, Shield } from 'lucide-react';

const Home = () => {
  const { isAuthenticated } = useAuth();

  return (
    <div className="space-y-16">
      {/* Hero Section */}
      <div className="text-center">
        <Scale className="mx-auto h-16 w-16 text-blue-600 mb-6" />
        <h1 className="text-4xl font-bold text-gray-900 mb-4">
          Democratizing Legal Understanding
        </h1>
        <p className="text-xl text-gray-600 mb-8 max-w-3xl mx-auto">
          Get AI-powered legal guidance and advice. Our system interprets your legal questions 
          and provides clear, culturally relevant advice with actionable insights.
        </p>
        <div className="space-x-4">
          {isAuthenticated ? (
            <>
              <Link
                to="/dashboard"
                className="inline-flex items-center px-6 py-3 bg-blue-600 text-white rounded-lg hover:bg-blue-700"
              >
                Go to Dashboard
              </Link>
              <Link
                to="/submit-query"
                className="inline-flex items-center px-6 py-3 bg-gray-100 text-gray-700 rounded-lg hover:bg-gray-200"
              >
                Submit Query
              </Link>
            </>
          ) : (
            <>
              <Link
                to="/register"
                className="inline-flex items-center px-6 py-3 bg-blue-600 text-white rounded-lg hover:bg-blue-700"
              >
                Get Started
              </Link>
              <Link
                to="/login"
                className="inline-flex items-center px-6 py-3 bg-gray-100 text-gray-700 rounded-lg hover:bg-gray-200"
              >
                Sign In
              </Link>
            </>
          )}
        </div>
      </div>

      {/* Features Section */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
        <div className="text-center p-6">
          <BookOpen className="mx-auto h-12 w-12 text-blue-600 mb-4" />
          <h3 className="text-lg font-semibold text-gray-900 mb-2">
            10 Legal Categories
          </h3>
          <p className="text-gray-600">
            From criminal law to family law, get guidance across major legal areas
          </p>
        </div>

        <div className="text-center p-6">
          <Users className="mx-auto h-12 w-12 text-blue-600 mb-4" />
          <h3 className="text-lg font-semibold text-gray-900 mb-2">
            Cultural Sensitivity
          </h3>
          <p className="text-gray-600">
            Advice that considers cultural context and community resources
          </p>
        </div>

        <div className="text-center p-6">
          <Shield className="mx-auto h-12 w-12 text-blue-600 mb-4" />
          <h3 className="text-lg font-semibold text-gray-900 mb-2">
            Secure & Private
          </h3>
          <p className="text-gray-600">
            Your legal queries are protected with enterprise-grade security
          </p>
        </div>
      </div>

      {/* Legal Categories Preview */}
      <div className="bg-gray-50 rounded-lg p-8">
        <h2 className="text-2xl font-bold text-gray-900 mb-6 text-center">
          Legal Areas We Cover
        </h2>
        <div className="grid grid-cols-2 md:grid-cols-5 gap-4">
          {[
            'Criminal Law',
            'Civil Law', 
            'Family Law',
            'Employment Law',
            'Contract Law',
            'Property Law',
            'Consumer Protection',
            'Immigration Law',
            'Tax Law',
            'Constitutional Law'
          ].map((category) => (
            <div key={category} className="bg-white p-3 rounded-md text-center text-sm font-medium text-gray-700">
              {category}
            </div>
          ))}
        </div>
      </div>

      {/* Disclaimer */}
      <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-6">
        <h3 className="text-lg font-semibold text-yellow-800 mb-2">Important Legal Disclaimer</h3>
        <p className="text-yellow-700">
          This system provides AI-generated legal information, not legal advice. The information 
          is for educational purposes only and should not replace professional legal counsel. 
          Laws vary by jurisdiction, and individual circumstances significantly affect legal outcomes. 
          Always consult with a qualified attorney for specific legal matters.
        </p>
      </div>
    </div>
  );
};

export default Home;