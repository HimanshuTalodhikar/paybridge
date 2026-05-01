import { useState } from 'react';
import axios from 'axios';
import toast from 'react-hot-toast';

export default function RegisterMerchant() {
  const [formData, setFormData] = useState({ businessName: '', email: '', password: '', callbackUrl: '' });
  const [apiKey, setApiKey] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const res = await axios.post('http://localhost:8080/api/merchants/register', formData);
      setApiKey(res.data.apiKey);
      localStorage.setItem('PAYBRIDGE_API_KEY', res.data.apiKey);
      toast.success('Merchant registered successfully!');
    } catch (err) {
      const errorMsg = err.response?.data || 'Registration failed';
      toast.error(typeof errorMsg === 'string' ? errorMsg : 'Registration failed');
    }
  };

  return (
    <div className="max-w-md mx-auto bg-white p-8 rounded-lg shadow-sm border mt-10">
      <h2 className="text-2xl font-bold mb-6 text-gray-800">Merchant Registration</h2>
      {apiKey ? (
        <div className="p-4 bg-green-50 border border-green-200 rounded-md">
          <p className="text-green-800 font-medium mb-2">Registration Successful!</p>
          <p className="text-sm text-gray-600 mb-1">Your API Key (Save it safely):</p>
          <code className="block p-2 bg-white rounded border text-indigo-600 font-mono text-sm break-all">{apiKey}</code>
        </div>
      ) : (
        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-700">Business Name</label>
            <input type="text" className="mt-1 block w-full rounded-md border-gray-300 shadow-sm p-2 border focus:border-indigo-500 focus:ring-indigo-500" required
              onChange={e => setFormData({...formData, businessName: e.target.value})} />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700">Email</label>
            <input type="email" className="mt-1 block w-full rounded-md border-gray-300 shadow-sm p-2 border focus:border-indigo-500 focus:ring-indigo-500" required
              onChange={e => setFormData({...formData, email: e.target.value})} />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700">Password</label>
            <input type="password" className="mt-1 block w-full rounded-md border-gray-300 shadow-sm p-2 border focus:border-indigo-500 focus:ring-indigo-500" required
              onChange={e => setFormData({...formData, password: e.target.value})} />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700">Callback URL (Webhook)</label>
            <input type="url" className="mt-1 block w-full rounded-md border-gray-300 shadow-sm p-2 border focus:border-indigo-500 focus:ring-indigo-500" required
              onChange={e => setFormData({...formData, callbackUrl: e.target.value})} />
          </div>
          <button type="submit" className="w-full flex justify-center py-2 px-4 border border-transparent rounded-md shadow-sm text-sm font-medium text-white bg-indigo-600 hover:bg-indigo-700">
            Register
          </button>
        </form>
      )}
    </div>
  );
}
