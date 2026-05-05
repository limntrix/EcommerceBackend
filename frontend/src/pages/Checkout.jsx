import { useState, useContext } from 'react';
import { useNavigate } from 'react-router-dom';
import { CartContext } from '../context/CartContext';
import api from '../api';

const Checkout = () => {
  const { cartItems, clearCart } = useContext(CartContext);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const navigate = useNavigate();

  const total = cartItems.reduce((sum, item) => sum + (item.product.price * item.quantity), 0);

  const handleCheckout = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');
    
    try {
      // Create an order via backend API
      // Since it's a generic order endpoint, adjust if it requires specific payload
      await api.post('/api/orders/create');
      
      // Clear cart locally or via API if the backend doesn't do it
      await clearCart();
      
      alert('Order placed successfully!');
      navigate('/');
    } catch (err) {
      setError('Failed to place order. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  if (cartItems.length === 0) {
    return (
      <div className="text-center py-20">
        <h2 className="text-3xl font-bold mb-4">No items to checkout</h2>
        <button onClick={() => navigate('/')} className="text-indigo-600 hover:underline">Return to Shop</button>
      </div>
    );
  }

  return (
    <div className="max-w-2xl mx-auto mt-8 bg-white p-8 rounded-2xl shadow-sm border border-slate-100 animate-fade-in">
      <h1 className="text-3xl font-bold text-slate-900 mb-8">Checkout</h1>
      
      {error && <div className="bg-red-50 text-red-600 p-3 rounded-lg mb-6 text-center">{error}</div>}
      
      <div className="mb-8 p-6 bg-slate-50 rounded-xl">
        <h2 className="text-xl font-semibold mb-4">Order Summary</h2>
        <div className="space-y-3 mb-4">
          {cartItems.map(item => (
            <div key={item.id} className="flex justify-between text-slate-600">
              <span>{item.quantity}x {item.product.name}</span>
              <span>${(item.product.price * item.quantity).toFixed(2)}</span>
            </div>
          ))}
        </div>
        <div className="border-t border-slate-200 pt-4 flex justify-between font-bold text-lg text-slate-900">
          <span>Total:</span>
          <span>${total.toFixed(2)}</span>
        </div>
      </div>

      <form onSubmit={handleCheckout} className="space-y-6">
        <div className="space-y-2">
          <label className="text-sm font-medium text-slate-700">Shipping Address</label>
          <textarea 
            required
            className="w-full px-4 py-3 rounded-xl border border-slate-200 focus:border-indigo-600 focus:ring-2 focus:ring-indigo-100 transition-all outline-none" 
            placeholder="Enter your full shipping address"
            rows="3"
          ></textarea>
        </div>
        
        <button 
          type="submit" 
          disabled={loading}
          className="w-full bg-indigo-600 text-white py-3 rounded-xl font-medium hover:bg-indigo-700 hover:shadow-lg transition-all disabled:opacity-70"
        >
          {loading ? 'Processing Order...' : 'Place Order'}
        </button>
      </form>
    </div>
  );
};

export default Checkout;
