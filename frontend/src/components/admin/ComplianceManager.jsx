import React, { useState, useEffect } from 'react';
import { Plus, Shield, AlertCircle } from 'lucide-react';
import api from '../../api/client';

const ComplianceManager = () => {
  const [frameworks, setFrameworks] = useState([]);
  const [policies, setPolicies] = useState([]);
  const [loading, setLoading] = useState(false);
  const [activeTab, setActiveTab] = useState('frameworks');

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    setLoading(true);
    try {
      const [frameworksRes, policiesRes] = await Promise.all([
        api.get('/compliance/frameworks'),
        api.get('/compliance/privacy-policies'),
      ]);
      setFrameworks(frameworksRes.data.frameworks);
      setPolicies(policiesRes.data.policies);
    } catch (error) {
      console.error('Error fetching compliance data:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex gap-4 border-b border-gray-200">
        <button
          onClick={() => setActiveTab('frameworks')}
          className={`px-4 py-2 border-b-2 transition ${
            activeTab === 'frameworks'
              ? 'border-blue-600 text-blue-600'
              : 'border-transparent text-gray-600 hover:text-gray-900'
          }`}
        >
          <div className="flex items-center gap-2">
            <Shield size={18} />
            Compliance Frameworks
          </div>
        </button>
        <button
          onClick={() => setActiveTab('policies')}
          className={`px-4 py-2 border-b-2 transition ${
            activeTab === 'policies'
              ? 'border-blue-600 text-blue-600'
              : 'border-transparent text-gray-600 hover:text-gray-900'
          }`}
        >
          <div className="flex items-center gap-2">
            <AlertCircle size={18} />
            Privacy Policies
          </div>
        </button>
      </div>

      {activeTab === 'frameworks' && (
        <div className="space-y-4">
          <h3 className="text-lg font-semibold text-gray-800">Compliance Frameworks</h3>
          {frameworks.map((fw) => (
            <div key={fw.id} className="bg-gray-50 p-4 rounded-lg border border-gray-200">
              <h4 className="font-semibold text-gray-800">{fw.name}</h4>
              <p className="text-sm text-gray-600 mt-1">{fw.description}</p>
              <span className={`inline-block mt-2 px-3 py-1 rounded text-xs font-medium ${
                fw.is_enabled ? 'bg-green-100 text-green-800' : 'bg-gray-100 text-gray-800'
              }`}>
                {fw.is_enabled ? 'Enabled' : 'Disabled'}
              </span>
            </div>
          ))}
        </div>
      )}

      {activeTab === 'policies' && (
        <div className="space-y-4">
          <h3 className="text-lg font-semibold text-gray-800">Data Privacy Policies</h3>
          {policies.map((policy) => (
            <div key={policy.id} className="bg-gray-50 p-4 rounded-lg border border-gray-200">
              <h4 className="font-semibold text-gray-800">{policy.name}</h4>
              <div className="mt-3 grid grid-cols-2 gap-4 text-sm text-gray-600">
                <div>
                  <span className="font-medium">GDPR:</span> {policy.gdpr_enabled ? '✓' : '✗'}
                </div>
                <div>
                  <span className="font-medium">CCPA:</span> {policy.ccpa_enabled ? '✓' : '✗'}
                </div>
                <div>
                  <span className="font-medium">Data Retention:</span> {policy.data_retention_days} days
                </div>
                <div>
                  <span className="font-medium">Encryption:</span> {policy.encryption_enabled ? '✓' : '✗'}
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default ComplianceManager;
